from rest_framework import serializers

from .models import PatientDoctorMapping
from patients.models import Patient


class MappingSerializer(serializers.ModelSerializer):

    patient_name = serializers.CharField(
        source='patient.name',
        read_only=True
    )

    doctor_name = serializers.CharField(
        source='doctor.name',
        read_only=True
    )

    class Meta:
        model = PatientDoctorMapping

        fields = [
            'id',
            'patient',
            'patient_name',
            'doctor',
            'doctor_name',
            'assigned_at',
        ]

        read_only_fields = [
            'id',
            'patient_name',
            'doctor_name',
            'assigned_at',
        ]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        request = self.context.get('request')

        self.fields['patient'].queryset = Patient.objects.none()

        if request and request.user.is_authenticated:
            self.fields['patient'].queryset = Patient.objects.filter(
                created_by=request.user
            )

    def validate(self, attrs):
        patient = attrs['patient']
        doctor = attrs['doctor']

        if PatientDoctorMapping.objects.filter(
            patient=patient,
            doctor=doctor
        ).exists():
            raise serializers.ValidationError(
                "This doctor is already assigned to this patient."
            )

        return attrs