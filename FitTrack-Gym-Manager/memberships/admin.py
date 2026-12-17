from django.contrib import admin
from .models import MembershipPlan, Membership


@admin.register(MembershipPlan)
class MembershipPlanAdmin(admin.ModelAdmin):

    list_display = (
        "name",
        "duration",
        "duration_days",
        "price",
        "is_active",
    )

    search_fields = ("name",)

    list_filter = ("duration", "is_active")


@admin.register(Membership)
class MembershipAdmin(admin.ModelAdmin):

    list_display = (
        "member",
        "plan",
        "start_date",
        "end_date",
        "status",
    )

    search_fields = (
        "member__full_name",
        "member__member_id",
        "plan__name",
    )

    list_filter = (
        "status",
        "start_date",
        "end_date",
    )

    readonly_fields = ("created_at", "updated_at")