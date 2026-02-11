from django.db import models
from django.contrib.auth.models import AbstractUser
from doctor.models import Doctor
import random

# Create your models here.
class Department(models.Model):
    department_name=models.CharField(max_length=100)
    department_description=models.TextField()
    department_image=models.ImageField(upload_to="department/",)
    def __str__(self):
        return self.department_name



# Create your models here.


class CustomUser(AbstractUser):
    phone = models.IntegerField(null=True)
    doctor_registration_number = models.CharField(max_length=50, null=True, blank=True)
    role=models.CharField(max_length=10)
    is_verified = models.BooleanField(default=False)  # to verifiy accoundtt in verified or not
    otp = models.CharField(max_length=10, null=True)  # to store otp at backend

    def generate_otp(self):
        otp = str(random.randint(1000, 9999)) + str(self.id)
        self.otp = otp
        self.save()

class DoctorSchedule(models.Model):
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE)
    date = models.DateField()
    start_time = models.TimeField()
    end_time = models.TimeField()
    slot_duration = models.IntegerField(default=20)

    def __str__(self):
        return f"{self.doctor.name} - {self.date}"