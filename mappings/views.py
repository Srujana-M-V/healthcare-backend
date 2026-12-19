from django.shortcuts import get_object_or_404
from rest_framework import generics, status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from patients.models import Patient
from .models import PatientDoctorMapping
from .serializers import MappingSerializer


class MappingListCreateView(generics.ListCreateAPIView):

    serializer_class = MappingSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return PatientDoctorMapping.objects.filter(
            patient__created_by=self.request.user
        ).select_related('patient', 'doctor').order_by('-assigned_at')


class MappingDetailView(generics.GenericAPIView):

    serializer_class = MappingSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return PatientDoctorMapping.objects.filter(
            patient__created_by=self.request.user
        ).select_related('patient', 'doctor')

    def get(self, request, pk):
        patient = get_object_or_404(
            Patient,
            pk=pk,
            created_by=request.user
        )

        mappings = self.get_queryset().filter(patient=patient)

        serializer = self.get_serializer(mappings, many=True)

        return Response(serializer.data)

    def delete(self, request, pk):
        mapping = self.get_object()
        mapping.delete()

        return Response(status=status.HTTP_204_NO_CONTENT)