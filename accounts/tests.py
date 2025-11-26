from django.test import TestCase
from django.contrib.auth.models import User
from django.urls import reverse

class AccountsTests(TestCase):
    def test_signup(self):
        response = self.client.post(reverse("accounts:signup"), {
            "username": "testuser",
            "email": "test@example.com",
            "password1": "StrongPass123!",
            "password2": "StrongPass123!",
        })
        self.assertEqual(response.status_code, 200)
        self.assertTrue(User.objects.filter(username="testuser").exists())

    def test_login(self):
        user = User.objects.create_user(username="tester", password="StrongPass123!")
        response = self.client.post(reverse("accounts:login"), {
            "username": "tester",
            "password": "StrongPass123!",
        })
        self.assertEqual(response.status_code, 302)  # ログイン成功でリダイレクト