from django.db import models
from django.conf import settings
from appointment.models import Appointment


# Create your models here.
class Doctor(models.Model):
    # user = models.OneToOneField(CustomUser, on_delete=models.CASCADE, null=True, blank=True)
    name = models.CharField(max_length=100)
    doctor_registration_number = models.CharField(max_length=50, null=True, blank=True)
    doc_image = models.ImageField(null=True)
    department = models.ForeignKey("app1.Department", on_delete=models.SET_NULL, null=True)
    working_status = models.BooleanField(default=True)

    def __str__(self):
        return f"Dr. {self.name} ({self.department})"


STATUS_CHOICES = [
    ('Pending', 'Pending'),
    ('Ongoing', 'Ongoing'),
    ('Completed', 'Completed'),
    ('NoShow', 'No Show'),
]
class Patient_consultation_details(models.Model):
    appointment = models.OneToOneField(Appointment,on_delete=models.CASCADE,related_name="consultation")
    patient = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    reason_for_visit=models.TextField(null=True, blank=True)
    medicine=models.TextField(null=True, blank=True)
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Pending'
    )

