import re

from rest_framework import serializers

from .models import Doctor


class DoctorSerializer(serializers.ModelSerializer):

    class Meta:
        model = Doctor

        fields = [
            'id',
            'name',
            'specialization',
            'email',
            'phone',
            'created_by',
            'created_at',
            'updated_at',
        ]

        read_only_fields = [
            'id',
            'created_by',
            'created_at',
            'updated_at',
        ]

    def validate_phone(self, value):
        if not re.fullmatch(r'\+?[0-9]{10,15}', value):
            raise serializers.ValidationError(
                "Enter a valid phone number with 10 to 15 digits."
            )

        return value