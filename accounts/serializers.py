from uuid import uuid4

from django.contrib.auth import get_user_model
from django.contrib.auth.password_validation import validate_password
from rest_framework import serializers

User = get_user_model()


class RegisterSerializer(serializers.ModelSerializer):
    name = serializers.CharField(
        max_length=150,
        write_only=True
    )

    password = serializers.CharField(
        write_only=True,
        validators=[validate_password],
        trim_whitespace=False
    )

    class Meta:
        model = User
        fields = ['id', 'name', 'email', 'password']
        read_only_fields = ['id']

    def validate_email(self, value):
        email = value.strip().lower()

        if User.objects.filter(email__iexact=email).exists():
            raise serializers.ValidationError(
                "A user with this email already exists."
            )

        return email

    def create(self, validated_data):
        return User.objects.create_user(
            username=uuid4().hex,
            first_name=validated_data['name'],
            email=validated_data['email'],
            password=validated_data['password']
        )