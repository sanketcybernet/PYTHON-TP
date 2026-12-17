from django.contrib import admin
from .models import Attendance


@admin.register(Attendance)
class AttendanceAdmin(admin.ModelAdmin):

    list_display = (
        "member",
        "attendance_date",
        "check_in",
        "check_out",
    )

    search_fields = (
        "member__full_name",
        "member__member_id",
    )

    list_filter = (
        "attendance_date",
    )

    readonly_fields = ("created_at",)

    ordering = ("-check_in",)