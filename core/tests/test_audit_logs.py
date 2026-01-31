from django.test import TestCase
from django.contrib.auth.models import User
from core.models import Organisation, AuditLog
from core.services.audit_service import log_action


class AuditLogTest(TestCase):

    def setUp(self):
        self.org = Organisation.objects.create(name="Audit Org")
        self.user = User.objects.create_user(username="auditor", password="pass")

    def test_audit_log_created(self):
        log_action(
            user=self.user,
            org=self.org,
            action="CREATE_INVOICE",
            metadata={"amount": 500}
        )

        log = AuditLog.objects.first()
        self.assertIsNotNone(log)
        self.assertEqual(log.action, "CREATE_INVOICE")
