from django.contrib import admin
from unfold.admin import ModelAdmin
from .models import Country, City, Airport

@admin.register(Country)
class CountryAdmin(ModelAdmin):
    search_fields = ["countryName", "countryCode, ContinentName"]

@admin.register(City)
class CityAdmin(ModelAdmin):
    pass

@admin.register(Airport)
class AirportAdmin(ModelAdmin):
    pass