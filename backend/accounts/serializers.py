from rest_framework import serializers
from .models import User
from companies.models import Company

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
  
