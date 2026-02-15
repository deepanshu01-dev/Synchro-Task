from django.db import models 
from django.contrib.auth.models import AbstractUser

# Create your models here.

class User(AbstractUser):
  ROLE_CHOICES =  (('ADMIN', "Company Admin"),('MEMBER', 'Team Member'),)

  company = models.ForeignKey('companies.Company', on_delete=models.CASCADE, null=True, blank=True)
  
  role = models.CharField(max_length=10, choices=ROLE_CHOICES, default="MEMBER")

  email = models.EmailField(unique=True)
  USERNAME_FIELD = 'email'
  REQUIRED_FIELDS = ['username']
  
