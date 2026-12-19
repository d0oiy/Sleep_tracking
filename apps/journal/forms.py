from django import forms

from .models import JournalEntry


class JournalEntryForm(forms.ModelForm):
    activities = forms.MultipleChoiceField(
        choices=JournalEntry.ACTIVITY_CHOICES,
        required=False,
        widget=forms.CheckboxSelectMultiple,
        label="Aktivitas sebelum tidur",
    )

    class Meta:
        model = JournalEntry
        fields = ["entry_date", "mood", "note", "activities"]
        widgets = {
            "entry_date": forms.DateInput(attrs={"type": "date"}),
            "note": forms.Textarea(attrs={"rows": 5, "placeholder": "Apa yang ingin kamu catat hari ini?"}),
        }
