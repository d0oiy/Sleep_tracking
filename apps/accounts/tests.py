from django.test import TestCase
from django.urls import reverse


class RegistrationTests(TestCase):
    def test_registration_creates_user_and_starts_authenticated_session(self):
        response = self.client.post(
            reverse("accounts:register"),
            {
                "first_name": "Nara",
                "username": "nara",
                "email": "nara@example.com",
                "password1": "Somnia-test-password-2026",
                "password2": "Somnia-test-password-2026",
            },
        )
        self.assertRedirects(response, reverse("dashboard:home"))
        self.assertTrue(response.wsgi_request.user.is_authenticated)
