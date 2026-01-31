from django.test import TestCase
from django.contrib.auth.models import User
from core.services.jwt_service import generate_jwt, decode_jwt


class SecurityTest(TestCase):

    def setUp(self):
        self.user = User.objects.create_user(username="secure_user", password="pass")

    def test_jwt_generation(self):
        token = generate_jwt(self.user)
        self.assertIsNotNone(token)

    def test_jwt_contains_user_id(self):
        token = generate_jwt(self.user)
        payload = decode_jwt(token)
        self.assertEqual(payload["user_id"], self.user.id)
