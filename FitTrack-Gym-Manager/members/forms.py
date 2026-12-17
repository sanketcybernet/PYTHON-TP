
from django import forms
from .models import Member


class MemberForm(forms.ModelForm):

    class Meta:
        model = Member

        fields = [
            "full_name",
            "email",
            "phone",
            "gender",
            "date_of_birth",
            "address",
            "emergency_contact",
            "profile_photo",
            "joining_date",
            "is_active",
        ]

        widgets = {
            "date_of_birth": forms.DateInput(
                attrs={"type": "date"}
            ),
            "joining_date": forms.DateInput(
                attrs={"type": "date"}
            ),
            "address": forms.Textarea(
                attrs={"rows": 3}
            ),
        }
