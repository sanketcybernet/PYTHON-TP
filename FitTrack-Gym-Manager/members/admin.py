from django.contrib import admin
from .models import Member


@admin.register(Member)
class MemberAdmin(admin.ModelAdmin):

    list_display = (
        "member_id",
        "full_name",
        "email",
        "phone",
        "gender",
        "joining_date",
        "is_active",
    )

    search_fields = (
        "member_id",
        "full_name",
        "email",
        "phone",
    )

    list_filter = (
        "gender",
        "is_active",
        "joining_date",
    )

    readonly_fields = (
        "member_id",
        "created_at",
        "updated_at",
    )

    ordering = ("-created_at",)