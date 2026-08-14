from django.db import models
from base.models import Patient
class Admission(models.Model):
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
    date_admission = models.DateTimeField(auto_now_add=True)
    diagnostic = models.TextField()
    from django.db import models

class Appointment(models.Model):
    patient_name = models.CharField(max_length=150, verbose_name="Nom du patient")
    doctor_name = models.CharField(max_length=150, verbose_name="Nom du médecin")
    date = models.DateField(verbose_name="Date du rendez-vous")
    time = models.TimeField(verbose_name="Heure du rendez-vous")
    reason = models.TextField(blank=True, null=True, verbose_name="Motif de la visite")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.patient_name} {self.doctor_name} - {self.date}"

class Constante(models.Model):
    URGENCY_CHOICES = [
        ('VERT', 'Vert (Normal / Stable)'),
        ('JAUNE', 'Jaune (Attention / Modéré)'),
        ('ROUGE', 'Rouge (Urgent / Critique)'),
        ('GRIS', 'Gris (Incertain / En attente)'),
    ]
    
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
    temperature = models.FloatField(blank=True, null=True)
    blood_pressure = models.CharField(max_length=20, blank=True, null=True)
    blood_sugar = models.FloatField(blank=True, null=True)
    urgency_degree = models.CharField(max_length=10, choices=URGENCY_CHOICES, default='VERT')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Constantes pour {self.patient.first_name} - {self.urgency_degree}"