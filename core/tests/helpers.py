from rest_framework_simplejwt.tokens import RefreshToken

def generate_jwt(user, org):
    refresh = RefreshToken.for_user(user)
    refresh["org_id"] = str(org.id)
    return str(refresh.access_token)
