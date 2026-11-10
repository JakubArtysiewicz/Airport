from celery import shared_task
from django.utils import timezone
from django.db import transaction
from django.contrib.auth import get_user_model
from FlightApp.models import Flight, FlightApprovalRequest, FlightStatus
from asgiref.sync import async_to_sync
from channels.layers import get_channel_layer


def notify_flight_update_data(flight_id, status):
    channel_layer = get_channel_layer()

    async_to_sync(channel_layer.group_send)(
        "flights",
        {
            "type": "flight_update",
            "flight_id": flight_id,
            "status": status,
        },
    )

    print(f"WEBSOCKET EVENT SENT: {flight_id} -> {status}")


@shared_task
def update_flight_status_completed():
    now = timezone.now()
    flights = Flight.objects.filter(
        flight_status=FlightStatus.IN_PROGRESS,
        flight_end_date__lte=now,
    )

    created = 0
    for flight in flights:
        _, was_created = FlightApprovalRequest.objects.get_or_create(
            flight=flight,
            approval_type=FlightApprovalRequest.ApprovalType.COMPLETION,
            defaults={
                "status": FlightApprovalRequest.ApprovalStatus.PENDING,
                "approval_type": FlightApprovalRequest.ApprovalType.COMPLETION,
            },
        )

        if was_created:
            created += 1

    print(f"Created flight approval requests completed: {created}")


@shared_task
def update_flight_status_in_progress():
    now = timezone.now()

    flights = (
        Flight.objects.filter(
            flight_status=FlightStatus.PLANNED,
            flight_start_date__lte=now,
        )
        .exclude(
            flight_approvals__approval_type=FlightApprovalRequest.ApprovalType.START
        )
        .distinct()
    )

    created = 0

    for flight in flights:
        _, was_created = FlightApprovalRequest.objects.get_or_create(
            flight=flight,
            approval_type=FlightApprovalRequest.ApprovalType.START,
            defaults={
                "status": FlightApprovalRequest.ApprovalStatus.PENDING,
            },
        )

        if was_created:
            created += 1

    print(f"Created flight approval requests in progress: {created}")


@shared_task
def apply_flight_approval(approval_flight_id, admin_id):
    User = get_user_model()

    with transaction.atomic():
        approval = (
            FlightApprovalRequest.objects.select_for_update()
            .select_related("flight")
            .get(pk=approval_flight_id)
        )

        admin_user = User.objects.get(pk=admin_id)

        if approval.status == FlightApprovalRequest.ApprovalStatus.APPROVED:
            if approval.approved_by_id is None:
                approval.approved_by = admin_user
                approval.save(update_fields=["approved_by"])
                return f"Request already approved by user {admin_id}"
            return "Request already approved"

        flight = approval.flight

        if approval.approval_type == FlightApprovalRequest.ApprovalType.START:
            if flight.flight_status != FlightStatus.PLANNED:
                return "Flight cannot be started"

            flight.flight_status = FlightStatus.IN_PROGRESS

        elif approval.approval_type == FlightApprovalRequest.ApprovalType.COMPLETION:
            if flight.flight_status != FlightStatus.IN_PROGRESS:
                return "Flight cannot be completed"

            flight.flight_status = FlightStatus.COMPLETED
        approval.status = FlightApprovalRequest.ApprovalStatus.APPROVED
        approval.approved_by = admin_user
        approval.save(update_fields=["status", "approved_by"])

        flight.save(update_fields=["flight_status"])

        flight_id = flight.pk
        flight_status = flight.flight_status

        transaction.on_commit(
            lambda: notify_flight_update_data(flight_id, flight_status)
        )

    return f"Flight nr: {approval_flight_id} changed"


@shared_task
def apply_delay_mark(approval_flight_id, admin_id):
    User = get_user_model()

    with transaction.atomic():
        approval = (
            FlightApprovalRequest.objects.select_for_update()
            .select_related("flight")
            .get(pk=approval_flight_id)
        )

        admin_user = User.objects.get(pk=admin_id)

        if approval.status == FlightApprovalRequest.ApprovalStatus.REJECTED:
            if approval.approved_by_id is None:
                approval.approved_by = admin_user
                approval.save(update_fields=["approved_by"])
                return f"Request already approved by user {admin_id}"
            return "Request already approved"

        flight = approval.flight

        if flight.flight_status != FlightStatus.PLANNED:
            return "Status already changed"

        approval.status = FlightApprovalRequest.ApprovalStatus.REJECTED
        approval.approved_by = admin_user
        approval.save(update_fields=["status", "approved_by"])

        flight.flight_status = FlightStatus.DELAYED
        flight.save(update_fields=["flight_status"])

        flight_id = flight.pk
        flight_status = flight.flight_status

        transaction.on_commit(
            lambda: notify_flight_update_data(flight_id, flight_status)
        )

    return f"Flight nr: {approval_flight_id} changed to DELAYED"
