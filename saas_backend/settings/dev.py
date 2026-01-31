from .base import *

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
