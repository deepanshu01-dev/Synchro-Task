from django.db import models
from django.conf import settings

# Create your models here.
class TenantModel(models.Model):
  company = models.ForeignKey('companies.Company', on_delete=models.CASCADE)
  created_at = models.DateTimeField(auto_now_add=True)
  updated_at = models.DateTimeField(auto_now=True)

  class Meta:
    abstract = True # django doesn't create a table for tenant model

class Project(TenantModel):
  name = models.CharField(max_length=200)
  description = models.TextField(blank=True)
  created_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True)

  def __str__(self):
    return self.name
  
class Task(TenantModel):
  PRIORITY_CHOICES = [('LOW', 'Low'),('MEDIUM', 'Medium'), ('HIGH','High')]
  STATUS_CHOICES = [('TODO', 'To Do'),('IN_PROGRESS', 'In Progress'),('DONE','Done'
  )]

  project = models.ForeignKey(Project, related_name='tasks', on_delete=models.CASCADE)
  title = models.CharField(max_length=250)
  description = models.TextField(blank=True)
  status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='TODO')
  priority = models.CharField(max_length=10, choices=PRIORITY_CHOICES, default='MEDIUM')
  assigned_to = models.ForeignKey(settings.AUTH_USER_MODEL, related_name='assigned_tasks', on_delete=models.SET_NULL, null=True)
  due_date = models.DateTimeField(null=True, blank=True)

  def __str__(self):
    return self.title


  
