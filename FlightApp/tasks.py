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
