from django.contrib import admin
from .models import Trainer


@admin.register(Trainer)
class TrainerAdmin(admin.ModelAdmin):

    list_display = (
        "full_name",
        "email",
        "phone",
        "specialization",
        "experience_years",
        "salary",
        "is_active",
    )

    search_fields = (
        "full_name",
        "email",
        "phone",
    )

    list_filter = (
        "specialization",
        "is_active",
    )

    readonly_fields = (
        "created_at",
        "updated_at",
    )

    ordering = ("full_name",)