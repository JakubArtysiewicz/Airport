from django.db import models


class Continents(models.TextChoices):
    ASIA = "AS", "Asia"
    AFRICA = "AF", "Africa"
    EUROPE = "EU", "Europe"
    NORTHAMERICA = "NA", "North America"
    SOUTHAMERICA = "SO", "South America"
    OCEANA = "OA", "Oceana"
    ANTARCTICA = "AN", "Antarctica"


class Country(models.Model):
    class Meta:
        verbose_name = "Country"
        verbose_name_plural = "Countries"

    country_name = models.CharField(
        max_length=100,
        null=False,
        blank=False,
        default=None,
        verbose_name="Country Name",
    )
    country_code = models.CharField(
        max_length=2, null=False, blank=False, default=None, verbose_name="Country Code"
    )
    continent_name = models.CharField(
        choices=Continents.choices,
        null=False,
        blank=False,
        default=None,
        max_length=100,
        verbose_name="Continent",
    )

    def __str__(self):
        return self.country_name


class City(models.Model):
    class Meta:
        verbose_name = "City"
        verbose_name_plural = "Cities"

    city_name = models.CharField(
        max_length=100, null=False, blank=False, default=None, verbose_name="City name"
    )
    city_code = models.CharField(
        max_length=3, null=False, blank=False, default=None, verbose_name="City code"
    )
    city_state = models.TextField(
        max_length=100, null=False, blank=False, default=None, verbose_name="City state"
    )
    country = models.ForeignKey(
        Country,
        null=False,
        blank=False,
        default=None,
        on_delete=models.CASCADE,
        verbose_name="Country",
    )

    def __str__(self):
        return self.city_name + " " + self.city_code


class Airport(models.Model):
    class Meta:
        verbose_name = "Airport"
        verbose_name_plural = "Airports"

    airport_name = models.CharField(
        max_length=100,
        blank=False,
        null=False,
        default=None,
        verbose_name="Airport Name",
    )
    airport_city = models.ForeignKey(
        City,
        on_delete=models.CASCADE,
        null=False,
        blank=False,
        default=None,
        verbose_name="Airport City",
    )

    def __str__(self):
        return self.airport_name + " " + self.airport_city.city_name


class SystemAirport(models.Model):
    current_airport = models.ForeignKey(
        Airport, on_delete=models.PROTECT, verbose_name="System airport"
    )

    def __str__(self):
        return self.current_airport.airport_name
