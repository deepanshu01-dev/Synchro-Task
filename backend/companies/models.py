from django.db import models
import uuid

# Create your models here.
class Company(models.Model):
  name = models.CharField(max_length=250)
  subdomain = models.SlugField(unique=True)
  created_at = models.DateTimeField(auto_now_add=True)

  def __str__(self):
    return self.name