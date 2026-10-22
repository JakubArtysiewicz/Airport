from django.db import models
from django.core.exceptions import ValidationError

from AirlineApp.models import Airline
from AirportsApp.models import Airport, SystemAirport

def get_system_airport():
    return SystemAirport.objects.get(pk=1).current_airport_id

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
        default=get_system_airport,
        on_delete=models.PROTECT,
        related_name="departing_flights",
    )
    flight_end_airport = models.ForeignKey(
        Airport,
        on_delete=models.PROTECT,
        related_name="arriving_flights",
    )
    flight_status = models.CharField(
        choices=FlightStatus.choices, default=FlightStatus.PLANNED
    )
    flight_start_date = models.DateTimeField()
    flight_end_date = models.DateTimeField()

    def __str__(self):
        return self.flight_name + " " + str(self.flight_start_date)

    def clean(self):
        super().clean()

        system_airport = SystemAirport.objects.filter(pk=1).first()

        if not system_airport:
            raise ValidationError("First Configurate System Airport")

        current_airport = system_airport.current_airport

        if (
            self.flight_start_airport_id != current_airport.pk
            and self.flight_end_airport_id != current_airport.pk
        ):
            raise ValidationError("Flight must start from or arrive to System Airport")

        if (
            self.flight_start_airport_id
            and self.flight_end_airport_id
            and self.flight_start_airport_id == self.flight_end_airport_id
        ):
            raise ValidationError("You can't start and end in same airport")
