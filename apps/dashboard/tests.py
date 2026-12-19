from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse


class PrivatePagesTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="nara", password="safe-test-password")
        self.client.login(username="nara", password="safe-test-password")

    def test_primary_pages_render_for_authenticated_user(self):
        for name in (
            "dashboard:home",
            "tracking:index",
            "journal:index",
            "routine:index",
            "insights:home",
            "profile:settings",
        ):
            with self.subTest(page=name):
                response = self.client.get(reverse(name))
                self.assertEqual(response.status_code, 200)
