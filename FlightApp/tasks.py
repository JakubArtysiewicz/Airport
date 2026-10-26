from celery import shared_task
from django.utils import timezone

from .models import Flight
from .models import FlightStatus


@shared_task
def update_flight_status_in_progress():
    now = timezone.now()

    updated = Flight.objects.filter(
        flight_status=FlightStatus.PLANNED,
        flight_start_date__lte=now,
    ).update(flight_status=FlightStatus.IN_PROGRESS)

    print(f"Updated flights: {updated}")

@shared_task
def update_flight_status_completed():
    now = timezone.now()
    updated = Flight.objects.filter(
        flight_status=FlightStatus.IN_PROGRESS,
        flight_start_date__lte=now,
    ).update(flight_status=FlightStatus.COMPLETED)

    print(f"Updated flights: {updated}")

