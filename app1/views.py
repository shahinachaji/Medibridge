
from django.shortcuts import render,redirect
from django.contrib.auth import login,authenticate,logout
from app1.forms import AdddepartmentForm,RegisterForm,LoginForm
from django.views import View
from django.contrib import messages
from appointment.models import Appointment
from doctor.models import Doctor
from datetime import date
from app1.models import Department,CustomUser

from django.http import HttpResponse

from django.core.mail import send_mail



# Create your views here.
from django.contrib.auth import authenticate,login
class Home(View):
    def get(self, request):
        return render(request, 'home.html')
class Adminhome(View):
    def get(self,request):
        return render(request, 'admindashboard.html')
class Doctorhome(View):
    def get(self,request):
        u=request.user
        print(u)

        reg_no = request.user.doctor_registration_number

        doctor = Doctor.objects.get(doctor_registration_number=reg_no)
        today = date.today()
        q = Appointment.objects.filter(doctor=doctor,date=today,token_number__isnull=False).order_by("token_number")
        count = q.count()
        allappointments = Appointment.objects.filter(doctor=doctor,token_number__isnull=False)
        totalcount = allappointments.count()

        context = {
            'data': q,
            'count': count,
            'totalcount': totalcount,
        }

        return render(request,'doctorhome.html',context)
# class Patienthome(View):
#     def get(self,request):
#         u=request.user
#         q=Appointment.objects.filter(patient_id=u)
#         context={'data':q}
#         return render(request, 'patienthome.html',context)

from datetime import date
#
# class Patienthome(View):
#     def get(self,request):
#         patient = request.user
#
#         # Get today's appointment of patient
#         my_appointment = Appointment.objects.filter(
#             patient=patient,
#             date=date.today()
#         ).first()
#
#         # if not my_appointment:
#         #     return render(request, "patienthome.html", {
#         #         "no_appointment": True
#         #     })
#
#         if my_appointment.consultation_status == "Completed":
#             return render(request, "patienthome.html", {
#                 "completed": True,
#                 "my_appointment": my_appointment,
#             })
#
#         doctor = my_appointment.doctor
#
#         # Get full queue for this doctor
#         queue = Appointment.objects.filter(
#             doctor=doctor,
#             date=date.today()
#         ).exclude(consultation_status="Completed").order_by("token_number")
#
#         # Now calling = first "Called"
#         now_calling = queue.filter(consultation_status="Called").first()
#
#         # How many ahead of this patient?
#         ahead = queue.filter(
#             token_number__lt=my_appointment.token_number
#         ).count()
#
#         context = {
#             "my_appointment": my_appointment,
#             "queue": queue,
#             "now_calling": now_calling,
#             "ahead": ahead
#         }
#         print (context)
#         return render(request, "patienthome.html", context)
#

# # more than 1 appointment for diff doctor exist
# class Patienthome(View):
#     def get(self, request):
#         patient = request.user
#         today = date.today()
#
#         # All today's appointments for this patient
#         appointments = Appointment.objects.filter(
#             patient=patient,
#             date=today
#         ).order_by("doctor__name")
#
#         if not appointments.exists():
#             return render(request, "patienthome.html", {"no_appointment": True})
#
#         appointment_data = []
#
#         for appt in appointments:
#
#             # If completed, no queue logic needed
#             if appt.consultation_status == "Completed":
#                 appointment_data.append({
#                     "appointment": appt,
#                     "completed": True
#                 })
#                 continue
#
#             # If not completed: build the queue
#             doctor = appt.doctor
#
#             queue = Appointment.objects.filter(
#                 doctor=doctor,
#                 date=today
#             ).exclude(consultation_status="Completed").order_by("token_number")
#
#             now_calling = queue.filter(consultation_status="Called").first()
#
#             ahead = queue.filter(token_number__lt=appt.token_number).count()
#
#             appointment_data.append({
#                 "appointment": appt,
#                 "completed": False,
#                 "queue": queue,
#                 "now_calling": now_calling,
#                 "ahead": ahead,
#             })
#
#         return render(request, "patienthome.html", {
#             "appointment_data": appointment_data
#         })

# more than 1 appointment for diff doctor exist
class Patienthome(View):
    def get(self, request):
        patient = request.user
        today = date.today()

        # All today's appointments for this patient
        appointments = Appointment.objects.filter(
            patient=patient,
            date=today
        ).order_by("doctor__name")

        if not appointments.exists():
            return render(request, "patienthome.html", {"no_appointment": True})

        appointment_data = []

        for appt in appointments:

            # 1️⃣ Consultation Completed → No queue needed
            if appt.consultation_status == "Completed":
                appointment_data.append({
                    "appointment": appt,
                    "completed": True
                })
                continue

            # 2️⃣ Token not created → patient hasn't checked in
            if appt.token_number is None:
                appointment_data.append({
                    "appointment": appt,
                    "waiting_checkin": True
                })
                continue

            # 3️⃣ Normal Queue Logic
            doctor = appt.doctor

            queue = Appointment.objects.filter(
                doctor=doctor,
                date=today
            ).exclude(consultation_status="Completed").order_by("token_number")

            now_calling = queue.filter(consultation_status="Called").first()

            # 👉 IMPORTANT: token_number is always safe here (NOT None)
            ahead = queue.filter(
                token_number__lt=appt.token_number
            ).count()

            appointment_data.append({
                "appointment": appt,
                "completed": False,
                "waiting_checkin": False,
                "queue": queue,
                "now_calling": now_calling,
                "ahead": ahead,
            })

        return render(request, "patienthome.html", {
            "appointment_data": appointment_data
        })
class About(View):
    def get(self,request):
        return render(request,'about.html')

class Adddepartment(View):
    def get(self,request):
        form_instance=AdddepartmentForm()
        context={'form':form_instance}
        return render(request,'adddepartment.html',context)

    def post(self, request):
        form_instance = AdddepartmentForm(request.POST, request.FILES)
        if form_instance.is_valid():
            form_instance.save()
        return render(request, "adddepartment.html")

class Register(View):
    # def post(self, request):
    #     form_instance = RegisterForm(request.POST)
    #     print(form_instance)
    #     if form_instance.is_valid():
    #         form_instance.save()
    #         return redirect('app1:login')
    #     else:
    #         print('error')
    #         return render(request, 'register.html', {'form': form_instance})
    def post(self, request):
            form_instance = RegisterForm(request.POST)
            if form_instance.is_valid():
                u=form_instance.save(commit=False)
                u.is_active=False
                u.save()
                u.generate_otp()
                send_mail(
                    "Django Auth OTP",
                    u.otp,
                    "shahina.chaji@gmail.com",
                    [u.email],
                    fail_silently=False,
                )
                return redirect('app1:verify')
            else:
                print('error')
                return render(request, 'register.html', {'form': form_instance})
    def get(self,request):
        form_instance = RegisterForm()
        context={'form':form_instance}
        return render(request,"register.html",context)

class Otp_verify(View):
    def post(self,request):
        o=request.POST['o']
        try:
            u=CustomUser.objects.get(otp=o) #if user record with matching otp exist
            u.is_verified=True
            u.is_active=True
            u.otp=None
            u.save()
            return redirect('app1:login')
        except:
            messages.error(request,'invalid otp')
            return redirect('app1:verify')


    def get(self, request):
        return render(request, 'verify.html')

class Login(View):
    def get(self, request):
        form_instance = LoginForm()
        context = {'form': form_instance}

        return render(request, "login.html",context)

    def post(self,request):
        form_instance=LoginForm(request.POST)
        if form_instance.is_valid():
            u=form_instance.cleaned_data['username']
            p=form_instance.cleaned_data['password']
            user=authenticate(username=u,password=p)
            if user and user.role=='Doctor':
                login(request,user)
                return redirect('app1:doctorhome')
            elif user and user.role=='Patient':
                login(request,user)
                return redirect('app1:patienthome')
            elif user and user.is_superuser:
                login(request,user)
                return redirect('app1:admindashboard')
            else:
                messages.error(request,'Username or Password is incorrect')
                return render(request, 'login.html', {'form': form_instance})

class Logout(View):
    def get(self,request):
        logout(request)
        return redirect('app1:login')


class Admin_dashboard(View):
    def get(self, request):

        departments = Department.objects.all()
        selected_dept = request.GET.get("department")
        selected_doctor = request.GET.get("doctor")

        # IMPORTANT: define empty variables
        doctors = []
        appointments = []

        today = date.today()

        if selected_dept:
            doctors = Doctor.objects.filter(department_id=selected_dept)

        if selected_doctor:
            appointments = Appointment.objects.filter(
                doctor_id=selected_doctor,
                date=today
            ).order_by("timeslot")

        context = {
            "departments": departments,
            "doctors": doctors,
            "appointments": appointments,
            "selected_dept": selected_dept,
            "selected_doctor": selected_doctor,
        }
        # print(context)
        # print(context["departments"][0].department_name)

        return render(request, "admindashboard.html", context)

from django.db.models import Max

def admincheckin(request, id):
    try:
        appointment = Appointment.objects.get(id=id)
    except Appointment.DoesNotExist:
        return HttpResponse("Appointment not found", status=404)

    # Only generate token if not already assigned
    if not appointment.token_number:

        # get highest token number for this doctor today
        last_token = Appointment.objects.filter(
            doctor=appointment.doctor,
            date=appointment.date
        ).aggregate(Max('token_number'))['token_number__max']

        # Next token = last_token + 1, or 1 if none
        next_token = (last_token or 0) + 1

        appointment.token_number = next_token
        appointment.status = "CheckedIn"
        appointment.save()

    return redirect(
        f"/admindashboard/?department={appointment.doctor.department_id}&doctor={appointment.doctor_id}"
    )
