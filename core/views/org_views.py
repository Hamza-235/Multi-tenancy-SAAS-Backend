from django.shortcuts import render
from django.http import JsonResponse
from core.models import Project

def List_projects(request):
    projects = Project.objects.filter(
        org_id = request.org_id,
        is_deleted = False 
    )
    return JsonResponse({"data":list(Project.values())})

