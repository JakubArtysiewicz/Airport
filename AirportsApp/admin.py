from django.contrib import admin
from unfold.admin import ModelAdmin
from .models import Country, City, Airport

@admin.register(Country)
class CountryAdmin(ModelAdmin):
    search_fields = ["country_name", "country_code", "continent_name"]
    list_display = ["country_name", "country_code", "continent_name"]
    list_filter = ["country_name", "country_code", "continent_name"]
    ordering = ["country_name"]

@admin.register(City)
class CityAdmin(ModelAdmin):
    search_fields = ["city_name", "city_code", "city_state", "country"]
    list_display = ["city_name", "city_code", "city_state", "country"]
    list_filter = ["city_name", "city_code", "city_state", "country"]
    ordering = ["city_name"]

@admin.register(Airport)
class AirportAdmin(ModelAdmin):
    pass