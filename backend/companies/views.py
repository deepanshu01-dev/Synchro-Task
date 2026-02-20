from django.shortcuts import render
from rest_framework import status, views, permissions
from rest_framework.response import Response
from .models import Invitation
from .services import send_invitation_email

# Create your views here.

class InviteMemberView(views.APIView):
  permission_classes = [permissions.IsAuthenticated]

  def post(self, request):
    if request.user.role != 'ADMIN':
      return Response({"error": "Only admins can invite members."}, status=status.HTTP_403_FORBIDDEN)
    
    email = request.data.get('email')
    role = request.data.get('role', 'MEMBER')
    invite = Invitation.objects.create(email-email, company=request.user.company, role=role, invited_by=request.user)

    send_invitation_email(invite)
    return Response({"message":"Invitation sent successfully."},status=status.HTTP_201_CREATED)
  
  


    
  
