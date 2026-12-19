from datetime import time

from django.conf import settings
from django.db import models
from django.core.validators import MaxValueValidator, MinValueValidator


class SleepPreference(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="sleep_preference")
    target_hours = models.DecimalField(
        max_digits=3,
        decimal_places=1,
        default=8,
        validators=[MinValueValidator(4), MaxValueValidator(12)],
    )
    bedtime = models.TimeField(default=time(22, 30))
    wake_time = models.TimeField(default=time(6, 30))
    reminder_enabled = models.BooleanField(default=False)
    reminder_time = models.TimeField(default=time(22, 0))
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Preferensi tidur — {self.user}"
