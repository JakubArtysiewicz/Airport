from celery import shared_task
from django.utils import timezone

from .models import Flight, FlightApprovalRequest
from .models import FlightStatus


# @shared_task
# def update_flight_status_in_progress():
#     now = timezone.now()
#
#     updated = Flight.objects.filter(
#         flight_status=FlightStatus.PLANNED,
#         flight_start_date__lte=now,
#     ).update(flight_status=FlightStatus.IN_PROGRESS)
#
#     print(f"Updated flights: {updated}")
#
# @shared_task
# def update_flight_status_completed():
#     now = timezone.now()
#     updated = Flight.objects.filter(
#         flight_status=FlightStatus.IN_PROGRESS,
#         flight_start_date__lte=now,
#     ).update(flight_status=FlightStatus.COMPLETED)
#
#     print(f"Updated flights: {updated}")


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
            return "Prośba nie została zatwierdzona"

        flight = approval.flight

        if flight.flight_status != FlightStatus.PLANNED:
            return "Lot nie ma już statusu PLANNED"

        flight.flight_status = FlightStatus.IN_PROGRESS
        flight.save(update_fields=["flight_status"])

    return f"Lot {flight.pk} zmieniony na IN_PROGRESS"
