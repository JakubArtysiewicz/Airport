from django.contrib import admin
from .models import Flight
from unfold.admin import ModelAdmin


@admin.register(Flight)
class Admin(ModelAdmin):
    search_fields = [
        "flight_name",
        "flight_airline__airline_name",
        "flight_status",
        "flight_start_airport",
        "flight_end_airport",
        "flight_start_date",
        "flight_end_date",
    ]
    list_display = [
        "flight_name",
        "flight_airline__airline_name",
        "flight_status",
        "flight_start_airport",
        "flight_end_airport",
        "flight_start_date",
        "flight_end_date",
    ]
    list_filter = [
        "flight_name",
        "flight_airline__airline_name",
        "flight_status",
        "flight_start_airport",
        "flight_end_airport",
        "flight_start_date",
        "flight_end_date",
    ]
    ordering = ["flight_name"]
