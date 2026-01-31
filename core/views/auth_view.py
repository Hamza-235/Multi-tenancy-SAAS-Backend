from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth import authenticate
from rest_framework_simplejwt.tokens import RefreshToken

from core.models import Membership
from core.services.audit_service import log_action

class LoginView(APIView):

    def post(self, request):
        username = request.data.get("username")
        password = request.data.get("password")

        user = authenticate(username=username, password=password)
        if not user:
            return Response(
                {"detail": "Invalid credentials"},
                status=status.HTTP_401_UNAUTHORIZED
            )

        membership = Membership.objects.filter(
            user=user, is_active=True
        ).first()

        if not membership:
            return Response(
                {"detail": "User has no active organisation"},
                status=403
            )

        refresh = RefreshToken.for_user(user)

       
        refresh["org_id"] = str(membership.org.id)
        refresh["role"] = membership.role

        
        log_action(
            user=user,
            org=membership.org,
            action="LOGIN",
            resource="Auth",
            ip=request.META.get("REMOTE_ADDR")
        )

        return Response({
            "refresh": str(refresh),
            "access": str(refresh.access_token),
        })
