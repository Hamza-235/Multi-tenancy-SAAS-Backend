import jwt
from django.conf import settings
from django.core.exceptions import PermissionDenied

def decode_jwt(token):
    try:
        payload = jwt.decode(
            token,
            settings.SECRECT_KEY,
            algorithms = ["HS256"]
            
        )
        return payload
    except jwt.ExpiredSignatureError:
        raise PermissionDenied("Token expired")
    except jwt.InvalidTokenError:
        raise PermissionDenied("Invalid Token")
    
    def validate_org_access(payload, request_org):
        if str(payload.get("org_id")) != str(request_org.id):
            raise PermissionDenied("Cross-tenant access denied")
        