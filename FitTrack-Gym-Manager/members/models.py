
import uuid

from django.db import models
from django.core.validators import RegexValidator
from django.utils import timezone


class Member(models.Model):

    class Gender(models.TextChoices):
        MALE = "MALE", "Male"
        FEMALE = "FEMALE", "Female"
        OTHER = "OTHER", "Other"

    member_id = models.CharField(
        max_length=20,
        unique=True,
        editable=False
    )

    full_name = models.CharField(max_length=120)

    email = models.EmailField(unique=True)

    phone = models.CharField(
        max_length=15,
        validators=[
            RegexValidator(
                regex=r"^\+?[0-9]{10,15}$",
                message="Enter a valid phone number."
            )
        ]
    )

    gender = models.CharField(
        max_length=10,
        choices=Gender.choices
    )

    date_of_birth = models.DateField()

    address = models.TextField()

    emergency_contact = models.CharField(max_length=15)

    profile_photo = models.ImageField(
        upload_to="members/profiles/",
        blank=True,
        null=True
    )

    joining_date = models.DateField(default=timezone.localdate)

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):
        if not self.member_id:
            self.member_id = f"NEX-{uuid.uuid4().hex[:10].upper()}"
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.member_id} - {self.full_name}"

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Gym Member"
        verbose_name_plural = "Gym Members"
