from rest_framework import serializers
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from .models import UserLogin


class RegisterSerializer(serializers.ModelSerializer):

    password = serializers.CharField(write_only=True)

    class Meta:
        model = UserLogin
        fields = ['username', 'email', 'password']

    def create(self, validated_data):
        return UserLogin.objects.create_user(**validated_data)
    def validate_email(self,value):
        return value.lower()


class LoginSerializer(TokenObtainPairSerializer):
    pass

