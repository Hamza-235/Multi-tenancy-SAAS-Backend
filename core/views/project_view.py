from rest_framework.generics import ListCreateAPIView
from rest_framework.permissions import IsAuthenticated
from core.permissions.is_admin import IsOrgAdmin
from core.models.project import Project
from core.serializers.project_serializer import ProjectSerializer

class ProjectListCreateView(ListCreateAPIView):
    permission_classes = [IsAuthenticated]
    serializer_class = ProjectSerializer

    def get_queryset(self):
        return Project.objects.filter(
            org=self.request.org
        )
    
    def get_permissions(self):
        if self.request.method == "POST":
            return [IsAuthenticated(), IsOrgAdmin()]
        return [IsAuthenticated()]    

   
    def perform_create(self, serializer):
        serializer.save(
            org=self.request.org
        )
