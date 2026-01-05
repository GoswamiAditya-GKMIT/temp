from rest_framework import serializers
from django.contrib.auth import get_user_model

User = get_user_model()


class UserListSerializer(serializers.Serializer):
    id = serializers.UUIDField()
    username = serializers.CharField()
    email = serializers.EmailField()
    first_name = serializers.CharField()
    last_name = serializers.CharField()
    role = serializers.CharField()
    created_at = serializers.DateTimeField()


class UserDetailSerializer(serializers.Serializer):
    id = serializers.UUIDField()
    username = serializers.CharField()
    email = serializers.EmailField()
    first_name = serializers.CharField()
    last_name = serializers.CharField()
    role = serializers.CharField()
    created_at = serializers.DateTimeField()
    updated_at = serializers.DateTimeField()

class UserMiniDetailSerializer(serializers.Serializer):
    id = serializers.UUIDField()
    username = serializers.CharField()
    email = serializers.EmailField()
    first_name = serializers.CharField()
    last_name = serializers.CharField()


# class UserUpdateSerializer(serializers.Serializer):
#     username = serializers.CharField(required=False)
#     email = serializers.EmailField(required=False)
#     first_name = serializers.CharField(required=False)
#     last_name = serializers.CharField(required=False)

#     def validate_username(self, value):
#         user = self.context["request"].user
#         if User.objects.filter(username=value).exclude(id=user.id).exists():
#             raise serializers.ValidationError("Username already in use.")
#         return value

#     def validate_email(self, value):
#         user = self.context["request"].user
#         if User.objects.filter(email=value).exclude(id=user.id).exists():
#             raise serializers.ValidationError("Email already in use.")
#         return value

#     def update(self, instance, validated_data):
#         for field, value in validated_data.items():
#             setattr(instance, field, value)
#         instance.save()
#         return instance
