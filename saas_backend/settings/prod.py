from .base import *
import os

DEBUG = True

SECRET_KEY = "20m32s+%v^@)@0&y!l_$3gblh-q-ph@-*q6nt@rut6)g_w!+9j"

ALLOWED_HOSTS = ['127.0.0.1',
    'localhost']

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.postgresql",
        "NAME": "saas_db",
        "USER": "saas_user",
        "PASSWORD": "password",
        "HOST": "localhost",
        "PORT": "5432",
    }
}

STATIC_ROOT = BASE_DIR / "staticfiles"

SECURE_SSL_REDIRECT = False
CSRF_COOKIE_SECURE = False
SESSION_COOKIE_SECURE = False
