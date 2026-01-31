from core.models.audit_log import AuditLog

def log_action (*,org , user ,action, metadata = None, ip = None):
    AuditLog.objects.create(
        user = user,
        org = org,
        action = action,
        metadata = metadata,
        ip_address = ip
    )