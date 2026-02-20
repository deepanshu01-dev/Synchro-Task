from django.shortcuts import render
from rest_framework import viewsets
from .models import Project, Task
from .serializers import ProjectSerializer , TaskSerializer
from rest_framework.views import APIView
from rest_framework.decorators import action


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

  @action(detail=False, methods=['get'])
  def kanban(self, request):
    tasks = self.get_queryset()
    board_data = {
      "todo": TaskSerializer(tasks.filter(status='TODO'), many=True).data, "in_progress": TaskSerializer(tasks.filter(status='IN_PROGRESS'), many=True).data, "done": TaskSerializer(tasks.filter(status='DONE'), many=True).data
    }
    return self.response(board_data)
  

  

