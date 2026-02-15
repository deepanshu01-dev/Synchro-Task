from django.shortcuts import render
from rest_framework import generics, permissions
from .serializers import CompanyRegistrationSerializer
# Create your views here.

class RegisterCompanyName(generics.CreateAPIView):
  serializer_class = CompanyRegistrationSerializer
  permission_classes = [permissions.AllowAny]


def login_page(request):
  return render(request, 'accounts/login.html')

def register_page(request):
  return render(request, 'accounts/register.html')

