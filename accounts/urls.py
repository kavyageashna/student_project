from django.urls import path
from .views import *


urlpatterns = [
    # FRONTEND HTML PAGES
    path('login/', login_page, name='login'),
    path('register/', register_page, name='register'),
    path('dashboard/', Dashboard, name='dashboard'),

    # BACKEND API
    path('api/login/', LoginView.as_view(), name='api_login'),
    path('api/register/', RegisterView.as_view(), name='api_register'),
]