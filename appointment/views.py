from django.shortcuts import render, redirect
from django.utils.decorators import method_decorator
from django.views import View
from django.views.decorators.csrf import csrf_exempt
from doctor.models import Doctor
from app1.models import DoctorSchedule
from appointment.models import Appointment
from django.contrib import messages
from django.utils.dateparse import parse_time
from datetime import datetime, timedelta
from django.core.mail import send_mail


import razorpay
from idna.idnadata import scripts


def generate_slots(start, end, duration):
    slots = []
    current = datetime.combine(datetime.today(), start)
    end_time = datetime.combine(datetime.today(), end)

    while current < end_time:
        slots.append(current.time())
        current += timedelta(minutes=duration)

    return slots


class Appointmentbooking(View):
    def get(self, request, i):

        doctor = Doctor.objects.get(id=i)

        # 1️⃣ Get all future schedules for this doctor
        schedules = DoctorSchedule.objects.filter(
            doctor=doctor,
            date__gte=datetime.today()
        ).order_by("date")

        if not schedules:
            messages.error(request, "No schedules available for this doctor.")
            return redirect("app1:patienthome")

        # 2️⃣ Get selected date from GET (URL)
        selected_date = request.GET.get("date")

        # If no date selected, choose the FIRST available date
        if not selected_date:
            selected_date = schedules.first().date.strftime("%Y-%m-%d")

        # 3️⃣ Load schedule of the selected date
        schedule = DoctorSchedule.objects.get(
            doctor=doctor,
            date=selected_date
        )

        # 4️⃣ Generate all slots for this schedule
        all_slots = generate_slots(
            schedule.start_time,
            schedule.end_time,
            schedule.slot_duration
        )

        # 5️⃣ Find booked slots for that date
        booked_slots = Appointment.objects.filter(
            doctor=doctor,
            date=schedule.date
        ).values_list("timeslot", flat=True)

        # 6️⃣ Slots available to book
        available_slots = [s for s in all_slots if s not in booked_slots]

        return render(request, "appointmentbooking.html", {
            "doctor": doctor,
            "schedules": schedules,      # All future dates
            "selected_date": selected_date,
            "schedule": schedule,
            "all_slots": all_slots,
            "booked_slots": booked_slots,
            "available_slots": available_slots,
        })





class ConfirmAppointment(View):

    def post(self, request):
        doctor_id = request.POST.get("doctor_id")
        date = request.POST.get("date")
        time = request.POST.get("timeslot")

        if not time:
            messages.error(request, "Please choose a valid timeslot.")
            return redirect("patient_dashboard")
        time_obj = parse_time(time)

        # razorpay client connection
        fee=400
        client=razorpay.Client(auth=('rzp_test_RckxKT0cvETA2U','yU82Zk5jN41xue9nj99QMeSv'))
        print(client)
        response_payment=client.order.create(dict(amount=fee*100,currency='INR'))
        print(response_payment)
        id=response_payment["id"]

        Appointment.objects.create(
            patient=request.user,
            doctor_id=doctor_id,
            date=date,
            timeslot=time_obj,
            status="Booked",
            payment_status="Pending",
            payment_id=id,

        )
        context={'payment':response_payment}
        messages.success(request, "Appointment booked successfully!")

        return render(request, "payment.html",context)



@method_decorator(csrf_exempt,name="dispatch")
class Paymentsuccess(View):
    def post(self, request,i,j):
        print(i)
        print(j)
        appointment=Appointment.objects.get(payment_id=j)
        appointment.payment_status="Paid"
        appointment.save()
        subject = "Appointment Confirmation"
        message = (
            f"Your appointment is confirmed!\n"
            f"Patient: {appointment.patient}\n"
            f"Doctor: {appointment.doctor}\n"
            f"Date: {appointment.date}\n"
            f"Time: {appointment.timeslot}\n"
            "Thank you for booking with us!"
        )
        print(message)
        print(appointment.patient.email)
        # Send email to logged-in patient's email
        send_mail(
            subject,
            message,
            "shahina.chaji@gmail.com",  # FROM
            [appointment.patient.email],  # TO
            fail_silently=False,
        )

        return render(request, "payment_success.html", {"appointment": appointment})


#
# def assign_token(appointment):
#     # If token already assigned → don’t assign again
#     if appointment.token_number:
#         return appointment.token_number
#
#     # Count how many already checked in
#     count = Appointment.objects.filter(
#         doctor=appointment.doctor,
#         date=appointment.date,
#         status="CheckedIn"
#     ).count()
#
#     appointment.token_number = count + 1
#     appointment.status = "CheckedIn"
#     appointment.save()
#     return appointment.token_number












