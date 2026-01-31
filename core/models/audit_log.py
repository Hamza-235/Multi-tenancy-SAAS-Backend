# core/models/audit_log.py
from django.db import models
from django.contrib.auth.models import User
from core.models.organisations import Organisation

class AuditLog(models.Model):
    ACTION_CHOICES = [("CREATE", "CREATE"),("UPDATE", "UPDATE"), ("DELETE","DELETE"), ("LOGIN","LOGIN"),]
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    org = models.ForeignKey(Organisation, on_delete=models.CASCADE)
    action = models.CharField(max_length=255)
    metadata = models.JSONField(null=True, blank=True)  # Add this
    ip_address = models.GenericIPAddressField(null=True, blank=True)  # Add this
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__ (self):
        return f"{self.user} {self.action} {self.resource}"
