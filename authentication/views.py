# authentication/views.py
from rest_framework import generics, status
from rest_framework.response import Response
from .serializers import RegistrationSerializer

from django.contrib.auth.models import User
from django.contrib.sites.shortcuts import get_current_site
from django.core.mail import send_mail
from django.utils.encoding import force_bytes, force_str
from django.utils.http import urlsafe_base64_encode, urlsafe_base64_decode
from django.contrib.auth.tokens import default_token_generator

from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView


#User Registration
class RegistrationView(generics.CreateAPIView):
    """
    Endpoint for new user registration.
    Sets user to inactive and sends a verification email.
    """
    serializer_class = RegistrationSerializer
    permission_classes = [] # Allow any user (unauthenticated)

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()

        # --- Email Confirmation Logic ---
        current_site = get_current_site(request)
        mail_subject = 'Activate your Account'
        
        uid = urlsafe_base64_encode(force_bytes(user.pk))
        token = default_token_generator.make_token(user)
        
        activation_link = f"http://{current_site.domain}/api/auth/verify/{uid}/{token}/"
        
        message = f"""
            Thank you for registering. Please click the link below to activate your account.
            
            {activation_link}
        """
        
        # This will print the email to your console
        send_mail(mail_subject, message, 'admin@el106.com', [user.email])
        
        return Response(
            {"message": "Registration successful. Please check your email (or console) to verify your account."}, 
            status=status.HTTP_201_CREATED
        )

#Email Confirmation
class ActivationView(APIView):
    """
    Endpoint to activate user account via UID and Token from email link.
    """
    permission_classes = [] # Allow any user

    def get(self, request, uidb64, token, format=None):
        try:
            uid = force_str(urlsafe_base64_decode(uidb64))
            user = User.objects.get(pk=uid)
        except(TypeError, ValueError, OverflowError, User.DoesNotExist):
            user = None

        if user is not None and default_token_generator.check_token(user, token):
            user.is_active = True
            user.save()
            return Response({"message": "Account successfully verified and activated! You can now log in."}, status=status.HTTP_200_OK)
        else:
            return Response({"error": "Activation link is invalid or has expired."}, status=status.HTTP_400_BAD_REQUEST)

# Test Endpoint
class ProtectedView(APIView):
    """
    A protected endpoint that requires a valid JWT access token.
    """
    permission_classes = [IsAuthenticated] # Requires login

    def get(self, request):
        return Response({"message": f"Hello, {request.user.username}! You are successfully authenticated."}, status=status.HTTP_200_OK)