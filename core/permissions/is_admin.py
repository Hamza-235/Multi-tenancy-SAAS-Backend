from rest_framework.permissions import BasePermission
from core.models.membership import Membership
from core.constants.roles import ADMIN

class IsOrgAdmin(BasePermission):
    def has_permission(self, request, view):
        if not request.user.is_authenticated:
            return False

        return Membership.objects.filter(
            user=request.user,
            org=request.org,
            role=ADMIN,
            is_active=True
        ).exists()
