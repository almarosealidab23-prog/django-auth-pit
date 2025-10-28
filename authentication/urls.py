# authentication/urls.py
# (You must create this file)

from django.urls import path
from .views import RegistrationView, ActivationView, ProtectedView

urlpatterns = [
    # /api/auth/register/
    path('register/', RegistrationView.as_view(), name='register'),
    
    # /api/auth/verify/<uid>/<token>/
    path('verify/<str:uidb64>/<str:token>/', ActivationView.as_view(), name='activate'),
    
    # /api/auth/protected/
    path('protected/', ProtectedView.as_view(), name='protected_view'),
]