from unfold.admin import ModelAdmin
from django.contrib import admin
from .models import FlightApprovalRequest, Flight
from django.template.loader import render_to_string
from django.utils.safestring import mark_safe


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


@admin.register(FlightApprovalRequest)
class FlightApprovalRequestAdmin(admin.ModelAdmin):
    list_display = (
        "flight",
        "status",
        "created_at",
        "approved_by",
        "approval_buttons",
    )

    list_filter = ("status", "created_at")
    search_fields = ("flight__flight_name",)
    readonly_fields = ("created_at",)

    @admin.display(description="Akcje")
    def approval_buttons(self, obj):
        return mark_safe(
            render_to_string(
                "admin/FlightApp/flightapprovalrequest/approval_buttons.html"
            )
        )
