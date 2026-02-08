from rest_framework import serializers
from .models import User


from rest_framework_simplejwt.serializers import TokenObtainPairSerializer

class UserSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ["id", "username", "email", "password", "role"]

    def create(self, validated_data):
        user = User(
            email=validated_data["email"],
            username=validated_data["username"],
            role=validated_data.get("role", "customer")
        )
        user.set_password(validated_data["password"])
        user.save()
        return user
    


class UsernameTokenObtainPairSerializer(TokenObtainPairSerializer):
    username_field = 'username'  # explicitly use username