from django.urls import path
from core.views.project_view import ProjectListCreateView
from core.views.auth_view import LoginView
from core.views.organisation_view import OrganisationCreateView
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

urlpatterns = [
    path("organisation/",OrganisationCreateView.as_view()),
    path("auth/login/",TokenObtainPairView.as_view(),name ="token_obtain_pair"),
    path("auth/refresh/", TokenRefreshView.as_view(),name = "token_refresh"),
    path("projects/", ProjectListCreateView.as_view()),
    path("auth/login/", LoginView.as_view()),
   
   ]