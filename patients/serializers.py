from datetime import date
import re

from rest_framework import serializers

from .models import Patient


class PatientSerializer(serializers.ModelSerializer):

    class Meta:
        model = Patient

        fields = [
            'id',
            'name',
            'date_of_birth',
            'gender',
            'phone',
            'address',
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

    def validate_date_of_birth(self, value):
        if value > date.today():
            raise serializers.ValidationError(
                "Date of birth cannot be in the future."
            )

        return value

    def validate_phone(self, value):
        if not re.fullmatch(r'\+?[0-9]{10,15}', value):
            raise serializers.ValidationError(
                "Enter a valid phone number with 10 to 15 digits."
            )

        return value