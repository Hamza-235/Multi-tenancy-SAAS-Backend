
from core.models import Organisation, Membership,Invoice
from core.auth.jwt import  decode_jwt, validate_org_access
from django.contrib.auth.models import User
from core.tests.helpers import generate_jwt
from django.urls import reverse
from django.test import TestCase

from rest_framework.test import APIClient
from rest_framework import status
 
def test_user_cannot_other_org_data(api_client):
    org_a = Organisation.objects.create(name ="Org A")
    org_b = Organisation.objects.create(name = "Org B")
    
    user_a = User.objects.create_user(email = "a@tets.com", password = "pass")
    Membership.objects.create(user = user_a , org =org_a)
    
    invoice_b = Invoice.objects.create(org = org_b, amount = 500)
    token = generate_jwt(user_a, org_a)
    response = api_client.get(
        "/api/invoices/", HTTP_AUTHORIZATION =f"Bearer {token}",
        HTTP_X_ORG_ID = str(org_b.id)
        
    )
    assert response.status_code == 403