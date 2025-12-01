from rest_framework import serializer
from .models import User

class UserSerializer(serializer.UserSerializer):
    class Meta:
        meta = User
        field = '__all__'