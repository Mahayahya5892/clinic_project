from rest_framework import serializers
from .models import Appointment
from base.serializers import PatientSerializer
from .models import Constante

class AppointmentSerializer(serializers.ModelSerializer):
    patient_detail = PatientSerializer(source='patient', read_only=True)
    class Meta:
        model = Appointment
        fields = '__all__'

class ConstanteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Constante
        fields = '__all__'
