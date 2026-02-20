from django.db import models
import uuid

# Create your models here.
class Company(models.Model):
  name = models.CharField(max_length=250)
  subdomain = models.SlugField(unique=True)
  created_at = models.DateTimeField(auto_now_add=True)

  def __str__(self):
    return self.name
  
class Invitation(models.Model):
  email = models.EmailField()
  company = models.ForeignKey(Company, on_delete=models.CASCADE)
  token = models.UUIDField(default=uuid.uuid4, unique=True, editable=False)
  role = models.CharField(max_length=10, choices=[('ADMIN', 'Admin'),('MEMBER','Member')], default='MEMBER')
  is_accepted = models.BooleanField(default=False)
  invited_by = models.ForeignKey('accounts.User', on_delete=models.SET_NULL, null=True)
  created_at = models.DateTimeField(auto_now_add=True)

  def __str__(self):
    return f"Invite for {self.email} to {self.company.name}"
  