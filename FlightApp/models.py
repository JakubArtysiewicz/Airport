from django.db import models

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
    flightName = models.CharField(max_length=100)
    flightAirline = models.ForeignKey(Airport, on_delete=models.CASCADE)
    flightStatus = models.CharField(choices=FlightStatus.choices,default=FlightStatus.PLANNED)
    flightStartDate = models.DateField()
    flightEndDate = models.DateField()
    def __str__(self):
        return self.flightName + " " + self.flightStartDate
