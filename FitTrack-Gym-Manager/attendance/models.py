from django.db import models
from members.models import Member


class Attendance(models.Model):

    member = models.ForeignKey(
        Member,
        on_delete=models.PROTECT,
        related_name="attendance_records"
    )

    check_in = models.DateTimeField()

    check_out = models.DateTimeField(
        blank=True,
        null=True
    )

    attendance_date = models.DateField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.member.full_name} - {self.attendance_date}"

    class Meta:
        ordering = ["-check_in"]
        verbose_name = "Attendance Record"
        verbose_name_plural = "Attendance Records"