from rest_framework import viewsets
from .models import Patient
from .serializers import PatientSerializer


class PatientViewSet(viewsets.ModelViewSet):
    queryset = Patient.objects.all()
    serializer_class = PatientSerializer

from .models import Appointment
from .serializers import AppointmentSerializer

class AppointmentViewSet(viewsets.ModelViewSet):
    queryset = Appointment.objects.all()
    serializer_class = AppointmentSerializer

from .models import Constante
from .serializers import ConstanteSerializer


class ConstanteViewSet(viewsets.ModelViewSet):
    queryset = Constante.objects.all().order_by('-created_at')
    serializer_class = ConstanteSerializer
