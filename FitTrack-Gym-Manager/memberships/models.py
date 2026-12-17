
from django.db import models
from django.core.validators import MinValueValidator
from decimal import Decimal


class MembershipPlan(models.Model):

    class Duration(models.TextChoices):
        MONTHLY = "MONTHLY", "Monthly"
        QUARTERLY = "QUARTERLY", "Quarterly"
        HALF_YEARLY = "HALF_YEARLY", "Half Yearly"
        YEARLY = "YEARLY", "Yearly"

    name = models.CharField(max_length=100, unique=True)

    duration = models.CharField(
        max_length=20,
        choices=Duration.choices
    )

    duration_days = models.PositiveIntegerField(
        validators=[MinValueValidator(1)]
    )

    price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(Decimal("0.01"))]
    )

    description = models.TextField(blank=True)

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.name} - ₹{self.price}"

    class Meta:
        ordering = ["price"]
        verbose_name = "Membership Plan"
        verbose_name_plural = "Membership Plans"

from members.models import Member
from django.utils import timezone


class Membership(models.Model):

    class Status(models.TextChoices):
        ACTIVE = "ACTIVE", "Active"
        EXPIRED = "EXPIRED", "Expired"
        CANCELLED = "CANCELLED", "Cancelled"

    member = models.ForeignKey(
        Member,
        on_delete=models.PROTECT,
        related_name="memberships"
    )

    plan = models.ForeignKey(
        MembershipPlan,
        on_delete=models.PROTECT,
        related_name="memberships"
    )

    start_date = models.DateField(default=timezone.localdate)

    end_date = models.DateField()

    status = models.CharField(
        max_length=15,
        choices=Status.choices,
        default=Status.ACTIVE
    )

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.member.full_name} - {self.plan.name}"

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Member Membership"
        verbose_name_plural = "Member Memberships"