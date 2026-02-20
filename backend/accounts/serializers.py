from rest_framework import serializers
from .models import User
from companies.models import Company, Invitation

class CompanyRegistrationSerializer(serializers.ModelSerializer):
  company_name = serializers.CharField(write_only=True)

  class Meta:
    model = User
    fields = ('email', 'password', 'username', 'company_name')
    extra_kwargs = {'password': {'write_only':True}}

  def create(self, validated_data):
    company = Company.objects.create(name=validated_data.pop('company_name'), subdomain=validated_data['username'])
    user = User.objects.create_user(**validated_data, company=company, role='ADMIN')
    return user
  
class AcceptInvitationSerializer(serializers.Serializer):
  token = serializers.UUIDField()
  password = serializers.CharField(write_only=True, min_length=8)
  first_name = serializers.CharField()
  last_name = serializers.CharField()

  def validate_token(self, value):
    try:
      invitaion = Invitation.objects.get(token=value, is_accepted=False)
    except Invitation.DoesNotExist:
      raise serializers.ValidationError("Invalid or expired Invitation token.")
    return value
  
  def save(self):
    token = self.validated_data['token']
    invitation = Invitation.objects.get(token=token)
    user = User.objects.create_user(username=invitation.email, password=self.validated_data['password'], first_name=self.validated_data['first_name'], last_name=self.validated_data['last_name'], company=invitation.company, role=invitation.role)
    invitation.is_accepted = True
    invitation.save()
    return user