from django.db import models

class FlightStatus(models.TextChoices):
    PLANNED = "PLA", "Planned"
    IN_PROGRESS = "INP", "In progress"
    DELAYED = "DEL", "Delayed"
    CANCELLED = "CAN", "Cancelled"
    COMPLETED = "COM", "Completed"

class Flight(models.Model):
    flightName = models.CharField(max_length=100)
    flightAirline = models.ForeignKey('Airline', on_delete=models.CASCADE)
    flightStatus = models.CharField(choices=FlightStatus.choices,default=FlightStatus.PLANNED)
    flightStartDate = models.DateField()
    flightEndDate = models.DateField()
