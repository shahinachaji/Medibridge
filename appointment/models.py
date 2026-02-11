from django.db import models
from django.conf import settings


class Appointment(models.Model):
    patient = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    doctor = models.ForeignKey("doctor.Doctor", on_delete=models.CASCADE)
    date = models.DateField()
    timeslot = models.TimeField()
    status = models.CharField(max_length=20, default="Booked")
    payment_status = models.CharField(max_length=10, default="Pending")
    payment_id=models.CharField()
    booking_created_at = models.DateTimeField(auto_now_add=True)
    token_number = models.IntegerField(null=True, blank=True)
    CONSULT_CHOICES = [
        ('Pending', 'Pending'),
        ('Ongoing', 'Ongoing'),
        ('Completed', 'Completed'),
    ]

    consultation_status = models.CharField(
        max_length=20,
        choices=CONSULT_CHOICES,
        default="Pending"
    )


    def __str__(self):
        return f"{self.patient} - {self.doctor} - {self.date} {self.timeslot} - {self.token_number} {self.consultation_status}"
