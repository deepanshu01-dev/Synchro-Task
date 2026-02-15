from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from .views import RegisterCompanyName, register_page, login_page

urlpatterns = [
  path('register/', RegisterCompanyName.as_view(), name='register'),
  path('login/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
  path('token/refresh', TokenRefreshView.as_view(), name='token_refresh'),
  path('register-page/', register_page, name='register'),
  path('login-page/', login_page, name='login'),
]

