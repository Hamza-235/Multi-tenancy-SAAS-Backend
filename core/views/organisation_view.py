from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework import status
from core.permissions import IsOrgAdmin
from core.models import Organisation, Membership
from core.serializers.orgaisation_serializer import OrganisationSerializer
from core.services.audit_service import log_action

class OrganisationCreateView(APIView):
    permission_classes = [IsAuthenticated, IsOrgAdmin]

    def post(self, request):
        serializer = OrganisationSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        org = serializer.save()

        Membership.objects.create(
            user=request.user,
            org=org,
            role="ADMIN"
        )
        log_action (
            user = request.user,
            org = org,
            action = "CREATE",
            resource = "organisation",
            metadata = {"org_id" : str(org.id)},
            ip = request.META.get("REMOTE_ADDR")
            
            
        )

        return Response(serializer.data, status = 201)
        
