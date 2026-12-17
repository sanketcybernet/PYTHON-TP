
from django.db import models
from members.models import Member


class Trainer(models.Model):

    class Specialization(models.TextChoices):
        WEIGHT_TRAINING = "WEIGHT", "Weight Training"
        CARDIO = "CARDIO", "Cardio"
        YOGA = "YOGA", "Yoga"
        ZUMBA = "ZUMBA", "Zumba"
        PERSONAL_TRAINING = "PERSONAL", "Personal Training"

    full_name = models.CharField(max_length=120)

    email = models.EmailField(unique=True)

    phone = models.CharField(max_length=15)

    specialization = models.CharField(
        max_length=20,
        choices=Specialization.choices
    )

    experience_years = models.PositiveIntegerField(default=0)

    salary = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    joining_date = models.DateField()

    profile_photo = models.ImageField(
        upload_to="trainers/profiles/",
        blank=True,
        null=True
    )

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.full_name

    class Meta:
        ordering = ["full_name"]
        verbose_name = "Gym Trainer"
        verbose_name_plural = "Gym Trainers"


# =====================================
# TRAINER - MEMBER ASSIGNMENT
# =====================================

class TrainerAssignment(models.Model):

    trainer = models.ForeignKey(
        Trainer,
        on_delete=models.PROTECT,
        related_name="assignments"
    )

    member = models.ForeignKey(
        Member,
        on_delete=models.PROTECT,
        related_name="trainer_assignments"
    )

    assigned_date = models.DateField(
        auto_now_add=True
    )

    notes = models.TextField(
        blank=True
    )

    is_active = models.BooleanField(
        default=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    def __str__(self):
        return f"{self.member.full_name} - {self.trainer.full_name}"

    class Meta:
        ordering = ["-assigned_date"]
        verbose_name = "Trainer Assignment"
        verbose_name_plural = "Trainer Assignments"
