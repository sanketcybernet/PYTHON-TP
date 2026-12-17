
from django import forms
from .models import Attendance


class AttendanceForm(forms.ModelForm):

    class Meta:
        model = Attendance

        fields = [
            "member",
            "check_in",
            "attendance_date",
        ]

        widgets = {
            "check_in": forms.DateTimeInput(
                attrs={"type": "datetime-local"}
            ),
            "attendance_date": forms.DateInput(
                attrs={"type": "date"}
            ),
        }
