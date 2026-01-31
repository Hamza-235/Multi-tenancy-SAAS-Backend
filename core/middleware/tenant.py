from django.core.exceptions import PermissionDenied
from core.models import Organisation

EXEMPT_PATHS = [
    "/api/auth/login/",
    "/api/auth/register/",
    "/api/organisation/",
]

class TenantMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        # ✅ Allow admin, auth, static, favicon
        if (
            request.path.startswith("/admin")
            or request.path.startswith("/static")
            or request.path.startswith("/favicon.ico")
        ):
            return self.get_response(request)

        org_id = request.headers.get("X-ORG-ID")

        if not org_id:
            raise PermissionDenied("X-ORG-ID header missing")

        request.org_id = org_id
        return self.get_response(request)