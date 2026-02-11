from django.shortcuts import render

# Create your views here.
from django.shortcuts import render
from django.views import View
from app1.models import Department,DoctorSchedule
from doctor.models import Doctor,Appointment
# Create your views here.
class Departmentview(View):
    def get(self,request):
        departments =Department.objects.all()
        data={'departments':departments}
        print(data)
        return render(request,'department.html',data)


class Booking(View):
    def get(self,request):
        return render(request,'chatbot.html')

def book_appointment(request, doctor_id):
    doctor = Doctor.objects.get(id=doctor_id)
    schedule = DoctorSchedule.objects.filter(doctor=doctor).first()

    slots = generate_slots(schedule.start_time, schedule.end_time, schedule.slot_duration)

    # Remove booked slots
    booked = Appointment.objects.filter(doctor=doctor, date=schedule.date).values_list('time', flat=True)

    available_slots = [s for s in slots if s not in booked]

    return render(request, 'patient/slots.html', {
        'doctor': doctor,
        'schedule': schedule,
        'available_slots': available_slots
    })



