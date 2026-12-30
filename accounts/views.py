from django.shortcuts import render
from .models import UserLogin
from .serializers import RegisterSerializer ,LoginSerializer
from rest_framework.generics import CreateAPIView
from rest_framework_simplejwt.views import TokenObtainPairView
from rest_framework .permissions import AllowAny
# Create your views here.


#CreateAPIView  createa a new user
#TokenObtainAPIView check the user and password and generate jwt.
from django.shortcuts import render

def login_page(request):
    return render(request, 'login.html')

def register_page(request):
    return render(request, 'register.html')
def Dashboard(request):
    return render(request,'dashboard.html')

class LoginView(TokenObtainPairView):
   
    serializer_class=LoginSerializer
    permission_classes = [AllowAny]

class RegisterView(CreateAPIView):
    serializer_class = RegisterSerializer
    permission_classes=[AllowAny]
    
    
