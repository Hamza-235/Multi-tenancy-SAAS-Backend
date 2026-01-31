from rest_framework.permissions import BasePermission
from core.models import Membership

class IsOrgAdmin(BasePermission):
    def has_permission(self, request, view):
        return Membership.objects.filter(
            user=request.user,
            org=request.org,
            role="ADMIN",
            is_active=True
        ).exists()
