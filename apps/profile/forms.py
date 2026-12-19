from django import forms
from django.contrib.auth.models import User

from .models import SleepPreference


class ProfileForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ["first_name", "last_name", "email"]

    def clean_email(self):
        email = self.cleaned_data["email"].strip().lower()
        if User.objects.filter(email__iexact=email).exclude(pk=self.instance.pk).exists():
            raise forms.ValidationError("Email ini sudah digunakan.")
        return email


class SleepPreferenceForm(forms.ModelForm):
    class Meta:
        model = SleepPreference
        fields = ["target_hours", "bedtime", "wake_time", "reminder_enabled", "reminder_time"]
        widgets = {
            "target_hours": forms.NumberInput(attrs={"min": "4", "max": "12", "step": "0.5"}),
            "bedtime": forms.TimeInput(attrs={"type": "time"}),
            "wake_time": forms.TimeInput(attrs={"type": "time"}),
            "reminder_time": forms.TimeInput(attrs={"type": "time"}),
        }
