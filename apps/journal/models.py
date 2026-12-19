from django.conf import settings
from django.db import models
from django.utils import timezone


class JournalEntry(models.Model):
    MOOD_CHOICES = [
        ("calm", "Tenang"),
        ("happy", "Bahagia"),
        ("okay", "Biasa saja"),
        ("anxious", "Cemas"),
        ("sad", "Sedih"),
        ("tired", "Lelah"),
    ]
    ACTIVITY_CHOICES = [
        ("reading", "Membaca"),
        ("screen", "Menggunakan layar"),
        ("caffeine", "Minum kafein"),
        ("exercise", "Olahraga"),
        ("meditation", "Meditasi"),
        ("shower", "Mandi air hangat"),
    ]
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="journal_entries")
    entry_date = models.DateField(default=timezone.localdate)
    mood = models.CharField(max_length=12, choices=MOOD_CHOICES)
    note = models.TextField(blank=True, max_length=2000)
    activities = models.JSONField(default=list, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-entry_date", "-created_at"]

    def __str__(self):
        return f"{self.user} — {self.entry_date}"

    @property
    def activity_labels(self):
        labels = dict(self.ACTIVITY_CHOICES)
        return [labels.get(value, value) for value in self.activities]
