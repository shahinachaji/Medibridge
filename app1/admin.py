from django.contrib import admin
from app1.models import Department,CustomUser,DoctorSchedule

# Register your models here.
admin.site.register(Department)
admin.site.register(CustomUser)
admin.site.register(DoctorSchedule)
