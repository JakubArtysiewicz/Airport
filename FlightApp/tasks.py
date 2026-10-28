from celery import shared_task
from django.db import transaction
from django.utils import timezone
from FlightApp.models import Flight

from FlightApp.models import Flight, FlightApprovalRequest, FlightStatus


@shared_task
def update_flight_status_in_progress():
    now = timezone.now()

    flights = Flight.objects.filter(
        flight_status=FlightStatus.PLANNED,
        flight_start_date__lte=now,
        flight_approval__isnull=True,
    )

    created = 0

    for flight in flights:
        _, was_created = FlightApprovalRequest.objects.get_or_create(
            flight=flight,
            defaults={
                "status": FlightApprovalRequest.ApprovalStatus.PENDING,
            },
        )

        if was_created:
            created += 1

    print(f"Created flight approval requests: {created}")


from celery import shared_task
from django.db import transaction
from django.contrib.auth import get_user_model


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

        if flight.flight_status != FlightStatus.PLANNED:
            return "Status already changed"

        approval.status = FlightApprovalRequest.ApprovalStatus.APPROVED
        approval.approved_by = admin_user
        approval.save(update_fields=["status", "approved_by"])

        flight.flight_status = FlightStatus.IN_PROGRESS
        flight.save(update_fields=["flight_status"])

    return f"Flight nr: {approval_flight_id} changed to IN_PROGRESS"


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

    return f"Flight nr: {approval_flight_id} changed to DELAYED"
