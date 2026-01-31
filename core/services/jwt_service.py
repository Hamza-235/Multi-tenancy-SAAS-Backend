# core/services/jwt_service.py
import jwt
from django.conf import settings
from datetime import datetime, timedelta

SECRET_KEY = getattr(settings, "SECRET_KEY", "unsafe-secret")

def generate_jwt(user):
    payload = {
        "user_id": user.id,
        "exp": datetime.utcnow() + timedelta(hours=1)
    }
    token = jwt.encode(payload, SECRET_KEY, algorithm="HS256")
    return token

def decode_jwt(token):
    payload = jwt.decode(token, SECRET_KEY, algorithms=["HS256"])
    return payload
