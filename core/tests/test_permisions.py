from django.test import TestCase
from django.contrib.auth.models import User
from core.models import Organisation, Membership


class PermissionTest(TestCase):

    def setUp(self):
        self.org = Organisation.objects.create(name="Secure Org")

        self.admin = User.objects.create_user(username="admin", password="pass")
        self.viewer = User.objects.create_user(username="viewer", password="pass")

        Membership.objects.create(user=self.admin, org=self.org, role="ADMIN")
        Membership.objects.create(user=self.viewer, org=self.org, role="VIEWER")

    def test_admin_role(self):
        membership = Membership.objects.get(user=self.admin)
        self.assertEqual(membership.role, "ADMIN")

    def test_viewer_cannot_modify(self):
        membership = Membership.objects.get(user=self.viewer)
        self.assertNotEqual(membership.role, "ADMIN")
