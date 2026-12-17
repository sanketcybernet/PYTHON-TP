from django.contrib import admin
from .models import Payment


@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):

    list_display = (
        "membership",
        "amount",
        "payment_method",
        "payment_status",
        "payment_date",
    )

    search_fields = (
        "membership__member__full_name",
        "membership__member__member_id",
        "transaction_id",
    )

    list_filter = (
        "payment_method",
        "payment_status",
        "payment_date",
    )

    readonly_fields = (
        "payment_date",
        "created_at",
    )

    ordering = ("-payment_date",)