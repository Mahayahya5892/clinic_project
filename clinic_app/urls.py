from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import PatientViewSet
from .views import AppointmentViewSet
from .views import ConstanteViewSet

router = DefaultRouter()
router.register(r'patients', PatientViewSet)
router.register(r'appointments', AppointmentViewSet)
router.register(r'constantes', ConstanteViewSet)

urlpatterns = [
    path('', include(router.urls)),
]