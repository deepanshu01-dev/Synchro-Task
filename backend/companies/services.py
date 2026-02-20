from django.core.mail import send_mail
from django.conf import settings

def send_invitation_email(invitation):
  invite_url = f"http//localhost:3000/accept-invite/{invitation.token}/"

  subject = f"you've been invited to join {invitation.company.name}"
  message = f"Click the link to join your team: {invite_url}"

  send_mail(subject, message, settings.DEFAULT_FROM_EMAIL, [invitation.email])

  