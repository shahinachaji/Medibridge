from django.shortcuts import render,redirect
from django.views import View
from doctor.models import Doctor,Patient_consultation_details
from appointment.models import Appointment
# Create your views here.
class Doctors(View):
    def get(self,request,i):
        doct=Doctor.objects.filter(department_id=i)
        context={'doctors':doct}
        return render(request,'doctors.html',context)

from django.db.models import Q

# Create your views here.
class Searchdoctor(View):
    def get(self,request):
        query=request.GET['q']
        print(query)

        if query:
            print("yes")
            print(query)
            # b=Doctor.objects.filter(Q(name__icontains=query)|Q(department__icontains=query))
                                #Q object is used to add logical or/ logical and in ORM queries
            b=Doctor.objects.filter(name__icontains=query)

            print(b)
            context={'data':b}
            return render(request,'search.html',context)
# Create your views here.




class ViewAppointment(View):
    def get(self, request, id):
        appointment = Appointment.objects.get(id=id)

        # If consultation record does not exist → create empty row
        try:
            consultation = appointment.consultation
        except Patient_consultation_details.DoesNotExist:
            consultation = Patient_consultation_details.objects.create(
                appointment=appointment,
                patient=appointment.patient
            )

        return render(request, "view_appointment.html", {
            "appointment": appointment,
            "consultation": consultation,
        })


class StartConsultation(View):
    def get(self, request, id):
        appointment = Appointment.objects.get(id=id)
        appointment.consultation_status = "Ongoing"
        appointment.save()
        return redirect('doctor:view_appointment', id=id)

# class SaveConsultation(View):
#     def post(self, request, id):
#         appointment = Appointment.objects.get(id=id)
#         consultation = appointment.consultation
#
#         consultation.reason_for_visit = request.POST.get("reason_for_visit")
#         consultation.medicine = request.POST.get("medicine")
#         consultation.status = "Completed"
#         consultation.save()
#
#         appointment.consultation_status = "Completed"
#         appointment.status = "Completed"
#         appointment.save()
#
#         return redirect('app1:doctorhome',)
#
class SaveConsultation(View):
    def post(self, request, id):
        appointment = Appointment.objects.get(id=id)
        consultation = appointment.consultation

        # 1. Save Consultation
        consultation.reason_for_visit = request.POST.get("reason_for_visit")
        consultation.medicine = request.POST.get("medicine")
        consultation.status = "Completed"
        consultation.save()

        # 2. Update Appointment
        appointment.consultation_status = "Completed"
        appointment.status = "Completed"
        appointment.save()

        # 3. Pick NEXT Appointment (no token table needed)
        next_appointment = Appointment.objects.filter(
            doctor = appointment.doctor,
            date = appointment.date,
            consultation_status = "Pending",
            token_number__gt = appointment.token_number
        ).order_by("token_number").first()
        print("h",next_appointment)

        if next_appointment:
            next_appointment.consultation_status ="Callled"
            next_appointment.save()
        print("hCALLED",next_appointment)

        return redirect('app1:doctorhome')
