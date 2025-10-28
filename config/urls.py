# config/urls.py
from django.contrib import admin
from django.urls import path, include
from django.views.generic import RedirectView  # Import for redirect
from rest_framework_simplejwt.views import (
    TokenObtainPairView,    # Login
    TokenRefreshView,
    TokenBlacklistView,     # Logout
)
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView

urlpatterns = [
    path('admin/', admin.site.urls),
    
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
    path('api/schema/swagger/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
    
    # /api/auth/token/ (LOGIN)
    path('api/auth/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    # /api/auth/token/refresh/
    path('api/auth/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    # /api/auth/token/blacklist/ (LOGOUT)
    path('api/auth/token/blacklist/', TokenBlacklistView.as_view(), name='token_blacklist'),
    
    # Includes all URLs from authentication/urls.py
    path('api/auth/', include('authentication.urls')),

    # Add this for the root path (redirects to Swagger UI)
    path('', RedirectView.as_view(url='/api/schema/swagger/'), name='home'),
]