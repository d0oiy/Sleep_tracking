from django.conf import settings
from django.db import models
from django.utils import timezone


class SleepSession(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="sleep_sessions")
    started_at = models.DateTimeField(default=timezone.now)
    ended_at = models.DateTimeField(null=True, blank=True)
    note = models.CharField(max_length=280, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-started_at"]

    @property
    def duration(self):
        if not self.ended_at:
            return None
        return self.ended_at - self.started_at

    @property
    def duration_hours(self):
        duration = self.duration
        return duration.total_seconds() / 3600 if duration else None

    def __str__(self):
        return f"{self.user} — {self.started_at:%Y-%m-%d}"
