from django.shortcuts import render
from rest_framework import generics, permissions, status
from .serializers import CompanyRegistrationSerializer
from django.contrib import messages
# Create your views here.

class RegisterCompanyName(generics.CreateAPIView):
  serializer_class = CompanyRegistrationSerializer
  permission_classes = [permissions.AllowAny]

