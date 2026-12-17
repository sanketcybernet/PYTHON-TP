
from django import forms
from .models import MembershipPlan, Membership


class MembershipPlanForm(forms.ModelForm):

    class Meta:
        model = MembershipPlan

        fields = [
            "name",
            "duration",
            "duration_days",
            "price",
            "description",
            "is_active",
        ]

        widgets = {
            "description": forms.Textarea(
                attrs={"rows": 3}
            ),
        }


class MembershipForm(forms.ModelForm):

    class Meta:
        model = Membership

        fields = [
            "member",
            "plan",
            "start_date",
            "end_date",
            "status",
        ]

        widgets = {
            "start_date": forms.DateInput(
                attrs={"type": "date"}
            ),
            "end_date": forms.DateInput(
                attrs={"type": "date"}
            ),
        }
