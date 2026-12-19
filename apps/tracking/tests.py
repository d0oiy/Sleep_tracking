from datetime import timedelta

from django.contrib.auth.models import User
from django.test import TestCase
from django.utils import timezone
from django.urls import reverse

from .models import SleepSession


class SleepTrackingTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="nara", password="safe-test-password")

    def test_session_duration_uses_recorded_start_and_finish(self):
        started = timezone.now() - timedelta(hours=7, minutes=30)
        session = SleepSession.objects.create(
            user=self.user, started_at=started, ended_at=started + timedelta(hours=7, minutes=30)
        )
        self.assertAlmostEqual(session.duration_hours, 7.5)

    def test_user_cannot_open_another_users_session(self):
        other = User.objects.create_user(username="other", password="safe-test-password")
        session = SleepSession.objects.create(user=other)
        self.client.login(username="nara", password="safe-test-password")
        response = self.client.get(f"/tracking/{session.pk}/")
        self.assertEqual(response.status_code, 404)

    def test_owner_can_start_and_finish_a_session(self):
        self.client.login(username="nara", password="safe-test-password")
        response = self.client.post(reverse("tracking:start"))
        self.assertRedirects(response, reverse("tracking:index"))
        session = SleepSession.objects.get(user=self.user, ended_at__isnull=True)
        response = self.client.post(reverse("tracking:finish", args=[session.pk]), {"note": "Bangun terasa segar."})
        session.refresh_from_db()
        self.assertRedirects(response, reverse("tracking:detail", args=[session.pk]))
        self.assertIsNotNone(session.ended_at)
        self.assertEqual(session.note, "Bangun terasa segar.")
