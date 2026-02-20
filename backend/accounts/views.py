from django.shortcuts import render
from rest_framework import generics, permissions, status
from .serializers import CompanyRegistrationSerializer, AcceptInvitationSerializer
from django.contrib import messages
from rest_framework import views
from rest_framework.response import Response
# Create your views here.

class RegisterCompanyName(generics.CreateAPIView):
  serializer_class = CompanyRegistrationSerializer
  permission_classes = [permissions.AllowAny]

class AcceptInvitationView(views.APIView):
  permission_classes = [permissions.AllowAny]

  def post(self, request):
    serializer = AcceptInvitationSerializer(data=request.data)
    if serializer.is_valid():
      user = serializer.save()
      return Response({"message": f"Welcome {user.first_name}! Your account is now active.", "email":user.email}, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)