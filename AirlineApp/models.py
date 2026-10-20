from django.db import models

from AirportsApp.models import City, Country


class Airline(models.Model):
    airline_name = models.CharField(max_length=100)
    country_of_origin = models.ForeignKey(
        Country, null=True, blank=True, default=None, on_delete=models.CASCADE
    )
    headquarter_city = models.ForeignKey(
        City, null=True, blank=True, default=None, on_delete=models.CASCADE
    )

    def __str__(self):
        return self.airline_name
