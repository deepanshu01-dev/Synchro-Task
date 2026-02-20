from django.urls import path
from .views import InviteMemberView

urlpatterns = [
  path('invite/', InviteMemberView.as_view(), name="invitation")
]