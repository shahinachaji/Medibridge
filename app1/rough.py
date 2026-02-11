from django.shortcuts import render, redirect
from django.views import View
from doctor.models import Doctor
from app1.models import DoctorSchedule
from appointment.models import Appointment
from datetime import datetime, timedelta
from django.contrib import messages
from django.utils.dateparse import parse_time



def generate_slots(start, end, duration):
    slots = []
    current = datetime.combine(datetime.today(), start)
    end_time = datetime.combine(datetime.today(), end)

    while current < end_time:
        slots.append(current.time())
        current += timedelta(minutes=duration)

    return slots


class Appointmentbooking(View):
    def get(self, request,i):

        # 1. Get doctor
        doctor = Doctor.objects.get(id=i)

        # 2. Get doctor schedule for today (or first schedule)
        schedule = DoctorSchedule.objects.filter(doctor=doctor).first()

        # 3. Generate all slots
        all_slots = generate_slots(
            schedule.start_time,
            schedule.end_time,
            schedule.slot_duration
        )

        # 4. Get booked slots
        booked_slots = Appointment.objects.filter(
            doctor=doctor,
            date=schedule.date
        ).values_list('timeslot', flat=True)

        # 5. Available slots
        available_slots = [s for s in all_slots if s not in booked_slots]

        return render(request, 'appointmentbooking.html', {
            'doctor': doctor,
            'schedule': schedule,
            'slots': all_slots,
            'booked_slots': booked_slots,
            'available_slots': available_slots
        })



class ConfirmAppointment(View):
    def post(self, request):
        doctor_id = request.POST.get("doctor_id")
        date = request.POST.get("date")
        time = request.POST.get("timeslot")

        print("DEBUG → timeslot received:", time)
        print("POST DATA:", request.POST)

        if not time:
            messages.error(request, "Invalid timeslot received.")
            return redirect("patient_dashboard")

        time_obj = parse_time(time)

        Appointment.objects.create(
            patient=request.user,
            doctor_id=doctor_id,
            date=date,
            timeslot=time_obj,
            status="Booked",
            payment_status="Pending"
        )

        messages.success(request, "Appointment booked successfully!")
        return render(request, "payment.html")

















app view

<!--{% extends 'base.html' %}-->
<!--{% load static %}-->

<!--{% block content %}-->
<!--<div class="container mt-4">-->

<!--    <h2>Book Appointment</h2>-->

<!--    <div class="card p-3">-->
<!--        <h4>Doctor: {{ doctor.name }}</h4>-->
<!--        <p><strong>Department:</strong> {{ doctor.department.name }}</p>-->
<!--        <p><strong>Date:</strong> {{ schedule.date }}</p>-->
<!--    </div>-->

<!--    <hr>-->

<!--    <h4>Choose a Time Slot</h4>-->

<!--    <div class="row mt-3">-->
<!--        {% for slot in slots %}-->
<!--            {% if slot in booked_slots %}-->
<!--                &lt;!&ndash; Booked Slot (Red) &ndash;&gt;-->
<!--                <div class="col-3 mb-2">-->
<!--                    <button class="btn btn-danger w-100" disabled>-->
<!--                        {{ slot|time:"h:i A" }}-->
<!--                    </button>-->
<!--                </div>-->
<!--            {% else %}-->
<!--                &lt;!&ndash; Available Slot (Green) &ndash;&gt;-->
<!--                <div class="col-3 mb-2">-->
<!--                    <form method="POST" action="{% url 'appointment:confirm_appointment' %}">-->
<!--    {% csrf_token %}-->
<!--    <input type="hidden" name="doctor_id" value="{{ doctor.id }}">-->
<!--    <input type="hidden" name="date" value="{{ schedule.date|date:'Y-m-d' }}">-->
<!--    <input type="hidden" name="timeslot" value="{{ slot|time:'H:i:s' }}">-->
<!--    <button class="btn btn-success w-100">-->
<!--        {{ slot|time:"h:i A" }}-->
<!--    </button>-->
<!--</form>-->
<!--                </div>-->
<!--            {% endif %}-->
<!--        {% endfor %}-->
<!--    </div>-->
<!--</div>-->
<!--{% endblock %}-->
