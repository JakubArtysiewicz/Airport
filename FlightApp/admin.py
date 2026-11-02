from unfold.admin import ModelAdmin
from django.contrib import admin
from .models import FlightApprovalRequest, Flight
from django.template.loader import render_to_string
from django.utils.safestring import mark_safe
from django.urls import path
from django.shortcuts import redirect
from django.contrib import messages

from .tasks import apply_flight_approval, apply_delay_mark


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
        "approval_type",
        "created_at",
        "approved_by",
        "approval_buttons",
    )

    list_filter = ("status", "created_at")
    search_fields = ("flight__flight_name",)
    readonly_fields = ("created_at",)

    def has_add_permission(self, request):
        return False


    # def get_queryset(self, request):
    #     queryset = super().get_queryset(request)
    #     return queryset.filter(
    #         status=FlightApprovalRequest.ApprovalStatus.PENDING
    #     )

    def changelist_view(self, request, extra_context=None):
        self._request = request
        return super().changelist_view(request, extra_context)

    @admin.display(description="Akcje")
    def approval_buttons(self, obj):
        return mark_safe(
            render_to_string(
                "Admin/FlightApp/flightapprovalrequest/approval_buttons.html",
                {"obj": obj},
                request=self._request,
            )
        )

    def get_urls(self):
        urls = super().get_urls()

        custom_urls = [
            path(
                "<int:approval_id>/approve-flight/",
                self.admin_site.admin_view(self.approve_flight),
                name="flightapprovalrequest-approve-flight",
            ),
            path(
                "<int:approval_id>/mark-as-delayed/",
                self.admin_site.admin_view(self.mark_flight_as_delayed),
                name="flightapprovalrequest-mark-as-delayed",
            ),
        ]

        return custom_urls + urls

    def approve_flight(self, request, approval_id):
        print("APPROVE FLIGHT:", request.method, approval_id)

        if request.method != "POST":
            return redirect("..")

        approval = self.get_object(request, approval_id)

        if approval is None:
            messages.error(request, "Approval id not found.")
            return redirect("..")

        apply_flight_approval.delay(approval.pk, request.user.pk)

        messages.success(request, "Approval change send.")
        return redirect(request.META.get("HTTP_REFERER", ".."))

    def mark_flight_as_delayed(self, request, approval_id):
        if request.method != "POST":
            return redirect("..")

        approval = self.get_object(request, approval_id)

        if approval is None:
            messages.error(request, "Approval id not found.")
            return redirect("..")

        apply_delay_mark.delay(approval.pk, request.user.pk)

        messages.error(request, "Flight marked as delayed.")
        return redirect(request.META.get("HTTP_REFERER", ".."))
