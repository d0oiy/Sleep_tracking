from datetime import datetime, time, timedelta

from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from apps.journal.models import JournalEntry
from apps.tracking.models import SleepSession


class SleepInsightsTests(TestCase):
    def test_schedule_and_mood_summary_use_recorded_sleep_data(self):
        user = User.objects.create_user(username="nara", password="safe-test-password")
        today = timezone.localdate()
        ended_at = timezone.make_aware(
            datetime.combine(today, time(6, 0)),
            timezone.get_current_timezone(),
        )
        SleepSession.objects.create(
            user=user,
            started_at=ended_at - timedelta(hours=8),
            ended_at=ended_at,
        )
        JournalEntry.objects.create(user=user, entry_date=today, mood="calm")
        self.client.login(username="nara", password="safe-test-password")

        response = self.client.get(reverse("insights:home"))

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.context["bedtime_consistency"], 100)
        self.assertEqual(response.context["mood_sleep_summary"][0]["average_hours"], 8.0)
        self.assertContains(response, "Istirahat pada hari yang kamu catat.")
