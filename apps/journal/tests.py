from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .models import JournalEntry


class JournalTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="nara", password="safe-test-password")

    def test_create_and_delete_journal_entry(self):
        self.client.login(username="nara", password="safe-test-password")
        response = self.client.post(
            reverse("journal:create"),
            {"entry_date": "2026-11-29", "mood": "calm", "note": "Hari terasa lebih ringan.", "activities": ["reading"]},
        )
        entry = JournalEntry.objects.get(user=self.user)
        self.assertRedirects(response, reverse("journal:detail", args=[entry.pk]))
        self.assertEqual(entry.activity_labels, ["Membaca"])
        response = self.client.post(reverse("journal:delete", args=[entry.pk]))
        self.assertRedirects(response, reverse("journal:index"))
        self.assertFalse(JournalEntry.objects.exists())
