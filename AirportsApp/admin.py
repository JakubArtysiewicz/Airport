from django.contrib import admin
from django.shortcuts import redirect
from unfold.admin import ModelAdmin
from .models import Country, City, Airport, SystemAirport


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
    search_fields = [
        "airport_name",
        "airport_city__city_name",
        "airport_city__country__country_name",
        "airport_city__country__continent_name",
    ]
    list_display = ["airport_name", "airport_city", "get_country", "get_continent"]
    list_filter = [
        "airport_name",
        "airport_city",
        "airport_city__country",
        "airport_city__country__continent_name",
    ]
    ordering = ["airport_name"]

    @admin.display(description="country")
    def get_country(self, obj):
        return obj.airport_city.country.country_name

    @admin.display(description="continent")
    def get_continent(self, obj):
        return obj.airport_city.country.continent_name


@admin.register(SystemAirport)
class SystemAirportAdmin(ModelAdmin):
    list_display = ("id", "current_airport")

    def has_module_permission(self, request):
        return False

    # def changelist_view(self, request, extra_context=None):
    #     return redirect("/admin/")

    def has_add_permission(self, request):
        return True

    def has_change_permission(self, request, obj=None):
        return True
