from django.contrib.auth.models import User
from core.services.audit_service import log_action
from django.http import JsonResponse

def create_user(request):
    # 1️⃣ Create the user FIRST
    new_user = User.objects.create_user(
        username=request.data["username"],
        password=request.data["password"],
        email=request.data.get("email"),
    )

    # 2️⃣ THEN log the audit entry
    log_action(
        org=request.org,
        user=request.user,
        action="CREATE_USER",
        metadata={"created_user_id": str(new_user.id)},
        ip_address=request.META.get("REMOTE_ADDR"),
    )

    return JsonResponse({"id": new_user.id})
