from rest_framework import serializers
from .models import Patient, Admission, Constante, Medicament, Consultation, Appointment, Ordonnance, LigneOrdonnance 

class PatientSerializer(serializers.ModelSerializer):
    class Meta:
        model = Patient
        fields = '__all__'

class MedicamentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Medicament
        fields = '__all__'

class AdmissionSerializer(serializers.ModelSerializer):
    patient_nom = serializers.ReadOnlyField(source='patient.nom')
    patient_prenom = serializers.ReadOnlyField(source='patient.prenom')
    
    class Meta:
        model = Admission
        fields = '__all__'

class ConstanteSerializer(serializers.ModelSerializer):
    patient_nom = serializers.ReadOnlyField(source='admission.patient.nom')
    patient_prenom = serializers.ReadOnlyField(source='admission.patient.prenom')
    
    class Meta:
        model = Constante
        fields = '__all__'

class ConsultationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Consultation
        fields = '__all__'

class LigneOrdonnanceSerializer(serializers.ModelSerializer):
    class Meta:
        model = LigneOrdonnance
        fields = ['id', 'medicament', 'posologie', 'duree']

class OrdonnanceSerializer(serializers.ModelSerializer):
    lignes = LigneOrdonnanceSerializer(many=True)

    class Meta:
        model = Ordonnance
        fields = ['id', 'consultation', 'date_creation', 'notes', 'lignes']

    def create(self, validated_data):
        lignes_data = validated_data.pop('lignes')
        ordonnance = Ordonnance.objects.create(**validated_data)
        for ligne_data in lignes_data:
            LigneOrdonnance.objects.create(ordonnance=ordonnance, **ligne_data)
        return ordonnance

class AppointmentSerializer(serializers.ModelSerializer):
    patient_detail = PatientSerializer(source='patient', read_only=True)
    
    class Meta:
        model = Appointment
        fields = '__all__'