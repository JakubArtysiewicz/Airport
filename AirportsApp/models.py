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
    countryName = models.CharField(max_length=100)
    countryCode = models.CharField(max_length=3)
    continentName = models.CharField(choices=Continents.choices,max_length=100)
    def __str__(self):
        return self.countryName

class City(models.Model):
    cityName = models.CharField(max_length=100)
    cityCode = models.CharField(max_length=3)
    cityState = models.TextField(max_length=100)
    country = models.ForeignKey(Country,null=True, blank=True, default=None, on_delete=models.CASCADE)
    def __str__(self):
        return self.cityName + " " + self.cityCode

class Airport(models.Model):
    airportName = models.CharField(max_length=100)
    airportCity = models.ForeignKey(City, on_delete=models.CASCADE)
    def __str__(self):
        return self.airportName + " " + self.airportCity.cityName