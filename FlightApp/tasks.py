from celery import shared_task
from django.utils import timezone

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


@shared_task
def apply_flight_approval(approval_id):
    from django.db import transaction

    with transaction.atomic():
        approval = (
            FlightApprovalRequest.objects.select_for_update()
            .select_related("flight")
            .get(pk=approval_id)
        )

        if approval.status != FlightApprovalRequest.ApprovalStatus.APPROVED:
            return "Wniosek nie został zatwierdzony"

        flight = approval.flight

        if flight.flight_status != FlightStatus.PLANNED:
            return "Lot nie ma już statusu PLANNED"

        flight.flight_status = FlightStatus.IN_PROGRESS
        flight.save(update_fields=["flight_status"])

    return "Status lotu zmieniony na IN_PROGRESS"
