
from django import forms
from .models import TrainerAssignment


class TrainerAssignmentForm(forms.ModelForm):

    class Meta:
        model = TrainerAssignment

        fields = [
            "trainer",
            "member",
            "notes",
            "is_active",
        ]

        widgets = {
            "notes": forms.Textarea(
                attrs={
                    "rows": 3,
                    "placeholder": "Enter assignment details..."
                }
            ),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields["trainer"].queryset = (
            self.fields["trainer"].queryset.filter(
                is_active=True
            )
        )

        self.fields["member"].queryset = (
            self.fields["member"].queryset.filter(
                is_active=True
            )
        )

    def clean(self):

        cleaned_data = super().clean()

        trainer = cleaned_data.get("trainer")
        member = cleaned_data.get("member")
        is_active = cleaned_data.get("is_active")

        if trainer and member and is_active:

            duplicate = TrainerAssignment.objects.filter(
                member=member,
                is_active=True
            ).exclude(
                pk=self.instance.pk
            )

            if duplicate.exists():
                self.add_error(
                    "member",
                    "This member already has an active trainer assignment."
                )

        return cleaned_data
