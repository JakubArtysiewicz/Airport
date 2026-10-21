from django.db import models

from AirlineApp.models import Airline
from AirportsApp.models import Airport


class FlightStatus(models.TextChoices):
    PLANNED = "PLA", "Planned"
    IN_PROGRESS = "INP", "In progress"
    DELAYED = "DEL", "Delayed"
    CANCELLED = "CAN", "Cancelled"
    COMPLETED = "COM", "Completed"


class Flight(models.Model):
    class Meta:
        verbose_name = "Flight"

    flight_name = models.CharField(max_length=100)
    flight_airline = models.ForeignKey(
        Airline, null=True, blank=True, default=None, on_delete=models.CASCADE
    )
    flight_start_airport = models.ForeignKey(
        Airport,
        null=True,
        blank=True,
        default=None,
        on_delete=models.CASCADE,
        related_name="departing_flights",
    )
    flight_end_airport = models.ForeignKey(
        Airport,
        null=True,
        blank=True,
        default=None,
        on_delete=models.CASCADE,
        related_name="arriving_flights",
    )
    flight_status = models.CharField(
        choices=FlightStatus.choices, default=FlightStatus.PLANNED
    )
    flight_start_date = models.DateTimeField()
    flight_end_date = models.DateTimeField()

    def __str__(self):
        return self.flight_name + " " + str(self.flight_start_date)
