
from django import forms
from .models import Trainer


class TrainerForm(forms.ModelForm):

    class Meta:
        model = Trainer

        fields = [
            "full_name",
            "email",
            "phone",
            "specialization",
            "experience_years",
            "salary",
            "joining_date",
            "profile_photo",
            "is_active",
        ]

        widgets = {
            "joining_date": forms.DateInput(
                attrs={"type": "date"}
            ),
        }
