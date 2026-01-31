from rest_framework_simplejwt.tokens import RefreshToken

def get_tokens_for_user(user, org):
    refresh = RefreshToken.for_user(user)
    
    refresh["org_id"] = str(org.id)
    refresh["role"] = user.get_role(org)
    refresh["permissions"] = user.get_permissions(org)
    
    return {
        "refresh" : str(refresh),
        "access" : str(refresh.access_token),
    
    }