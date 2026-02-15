from django.shortcuts import render
from rest_framework import viewsets
from .models import Project, Task
from .serializers import ProjectSerializer , TaskSerializer
from rest_framework.views import APIView


# Create your views here.
class TenantViewSet(viewsets.ModelViewSet):
  def get_queryset(self): 
    return self.queryset.filter(company=self.request.user.company)
  
  def perform_create(self, serializer): # automatically assign the company of the user creating the obj
    serializer.save(company=self.request.user.company)
    
class ProjectViewSet(TenantViewSet):
  queryset = Project.objects.all()
  serializer_class = ProjectSerializer

class TaskViewSet(TenantViewSet):
  queryset = Task.objects.all()
  serializer_class = TaskSerializer
  

