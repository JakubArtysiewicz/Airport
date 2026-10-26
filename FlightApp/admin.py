from unfold.admin import ModelAdmin

from django.contrib import admin, messages
from django.db import transaction
from django.utils import timezone

from .models import FlightApprovalRequest, Flight
from .tasks import apply_flight_approval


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
    )

    list_filter = ("status", "created_at")

    actions = ["approve_requests", "reject_requests"]

    @admin.action(description="Zatwierdź rozpoczęcie lotu")
    def approve_requests(self, request, queryset):
        approved_count = 0

        with transaction.atomic():
            for approval in queryset.select_related("flight"):
                if approval.status != FlightApprovalRequest.ApprovalStatus.PENDING:
                    continue

                approval.status = FlightApprovalRequest.ApprovalStatus.APPROVED
                approval.approved_by = request.user
                approval.decided_at = timezone.now()

                approval.save(
                    update_fields=[
                        "status",
                        "approved_by",
                        "decided_at",
                    ]
                )

                transaction.on_commit(
                    lambda approval_id=approval.pk: apply_flight_approval.delay(
                        approval_id
                    )
                )

                approved_count += 1

        self.message_user(
            request,
            f"Zatwierdzono {approved_count} próśb.",
            messages.SUCCESS,
        )

    @admin.action(description="Odrzuć prośbę")
    def reject_requests(self, request, queryset):
        rejected_count = queryset.filter(
            status=FlightApprovalRequest.ApprovalStatus.PENDING
        ).update(
            status=FlightApprovalRequest.ApprovalStatus.REJECTED,
            approved_by=request.user,
            decided_at=timezone.now(),
        )

        self.message_user(
            request,
            f"Odrzucono {rejected_count} próśb.",
            messages.WARNING,
        )
