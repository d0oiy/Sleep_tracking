from django import forms

from .models import SleepSession


class SessionNoteForm(forms.ModelForm):
    class Meta:
        model = SleepSession
        fields = ["note"]
        widgets = {"note": forms.TextInput(attrs={"placeholder": "Catatan singkat (opsional)"})}
