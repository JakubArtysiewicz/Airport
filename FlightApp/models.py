import uuid

from django.db import models
from django.core.exceptions import ValidationError

from AirlineApp.models import Airline
from AirportsApp.models import Airport, SystemAirport
from django.conf import settings


def get_system_airport():
    systemAirport = SystemAirport.objects.filter(pk=1).first()
    if systemAirport is None:
        return None
    return systemAirport.current_airport_id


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


class FlightApprovalRequest(models.Model):
    class ApprovalType(models.TextChoices):
        START = "START", "Start flight"
        COMPLETION = "COMPLETION", "Complete flight"

    approval_type = models.CharField(
        max_length=20,
        choices=ApprovalType.choices,
        default=ApprovalType.START,
    )

    class ApprovalStatus(models.TextChoices):
        PENDING = "PENDING", "Waiting for approval"
        APPROVED = "APPROVED", "Approved"
        REJECTED = "REJECTED", "Rejected"

    flight = models.ForeignKey(
        Flight, on_delete=models.CASCADE, related_name="flight_approvals"
    )

    status = models.CharField(
        max_length=10,
        choices=ApprovalStatus.choices,
        default=ApprovalStatus.PENDING,
    )

    created_at = models.DateTimeField(auto_now_add=True)

    decided_by = models.DateTimeField(null=True, blank=True)

    approved_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
    )

    def __str__(self):
        return f"Zatwierdzenie lotu {self.flight_id}: {self.get_status_display()}"
