from rest_framework import viewsets, permissions
from .permissions import IsMedecinGroup, IsInfirmiereGroup, IsMedecinOrInfirmiere
from django.db.models import Case, When, Value, IntegerField
from .models import Patient, Admission, Constante, Medicament, Consultation, Appointment, Ordonnance
from .serializers import (
    PatientSerializer,
    AdmissionSerializer,
    ConstanteSerializer,
    MedicamentSerializer,
    ConsultationSerializer,
    AppointmentSerializer,
    OrdonnanceSerializer
)

class PatientViewSet(viewsets.ModelViewSet):
    queryset = Patient.objects.all().order_by('-id')
    serializer_class = PatientSerializer
    permission_classes = [IsMedecinOrInfirmiere]

class AdmissionViewSet(viewsets.ModelViewSet):
    queryset = Admission.objects.all().order_by('-created_at')
    serializer_class = AdmissionSerializer
    permission_classes = [IsMedecinOrInfirmiere]

    def get_queryset(self):
        
        return Admission.objects.all().order_by(
            models.Case(
            models.When(degre_urgence='tres_urgent', then=models.Value(1)),
            models.When(degre_urgence='urgent', then=models.Value(2)),
            default=models.Value(3),
            output_field=models.IntegerField(),
            ),
            '-date_admission'
        )

class ConstanteViewSet(viewsets.ModelViewSet):
    queryset = Constante.objects.all()
    serializer_class = ConstanteSerializer
    permission_classes = [IsMedecinOrInfirmiere]

    def perform_create(self, serializer):
        constante = serializer.save()

        Admission = constante.admission
        if admission:
            admission.status = 'chez_medecin'
            admission.save()

    def get_queryset(self):      
        urgency_priority = Case(      
            When(degre_urgence='ROUGE', then=Value(1)),      
            When(degre_urgence='JAUNE', then=Value(2)),      
            When(degre_urgence='VERT', then=Value(3)),      
            When(degre_urgence='GRIS', then=Value(4)),      
            default=Value(5),      
            output_field=IntegerField(),      
        )      
        return Constante.objects.annotate(urgency_priority=urgency_priority).order_by('urgency_priority')      
      
    def perform_create(self, serializer):      
        serializer.save(infirmiere=self.request.user)

class MedicamentViewSet(viewsets.ModelViewSet):
    queryset = Medicament.objects.all()
    serializer_class = MedicamentSerializer
    def get_permissions(self):
        
        if self.action in ['create', 'update', 'destroy']:
            return [IsMedecinGroup()]
        
        return [IsMedecinOrInfirmiere()]

class ConsultationViewSet(viewsets.ModelViewSet):
    queryset = Consultation.objects.all()
    serializer_class = ConsultationSerializer
    permission_classes = [IsMedecinOrInfirmiere]

    def perform_create(self, serializer):
        consultation = serializer.save()

        Admission = consultation.admission
        if admission:
            admission.status = 'fini'
            admission.save()

    def get_queryset(self):
        user = self.request.user
        
        if user.groups.filter(name='Medecin').exists():
            return Consultation.objects.filter(medecin=user).order_by('-created_at')
        return Consultation.objects.all().order_by('-created_at')

    def perform_create(self, serializer):      
        serializer.save(medecin=self.request.user)

class OrdonnanceViewSet(viewsets.ModelViewSet):
    queryset = Ordonnance.objects.all()
    serializer_class = OrdonnanceSerializer
    permission_classes = [IsMedecinGroup]

class AppointmentViewSet(viewsets.ModelViewSet):
    queryset = Appointment.objects.all()
    serializer_class = AppointmentSerializer
    permission_classes = [IsMedecinOrInfirmiere]

    def get_queryset(self):
        
        return Appointment.objects.all().order_by('date_rendez_vous')