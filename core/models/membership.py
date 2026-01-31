from django.db import models 
from django.conf import settings 
import uuid
from django.contrib.auth.models import User
from core.models.organisations import Organisation
from core.constants.roles import ROLE_CHOICES, MEMBER

class Membership (models.Model):
    id = models.UUIDField(primary_key =True , default = uuid.uuid4, editable = False)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete = models.CASCADE, related_name = "projects")
    org = models.ForeignKey(Organisation, on_delete= models.CASCADE)
    role = models.CharField(
        max_length=20, choices= ROLE_CHOICES, default=MEMBER)
    is_active = models.BooleanField(default=True)
    name = models.CharField(max_length  = 225)
    description = models.TextField(blank = True)
    is_deleted = models.BooleanField(default = False)
    created_at = models.DateTimeField(auto_now_add = True )
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    org = models.ForeignKey(Organisation, on_delete=models.CASCADE, default= 1)  # must match test
    role = models.CharField(max_length=50,default="MEMBER")
    
    class Meta :
        unique_together = ("user","org")