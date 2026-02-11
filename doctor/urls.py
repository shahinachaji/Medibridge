"""
URL configuration for medibridgepro project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path,include

from doctor import views

app_name = "doctor"

urlpatterns = [
    # path('admin/', admin.site.urls),
    path('doctors/<int:i>',views.Doctors.as_view(),name='doctors'),
                 path('searchdoctor', views.Searchdoctor.as_view(), name='searchdoctor'),

                 path('appointment/<int:id>/',views.ViewAppointment.as_view(), name='view_appointment'),
path('appointment/start/<int:id>/',views.StartConsultation.as_view(), name='start_consultation'),
path('appointmentsave/<int:id>/',views.SaveConsultation.as_view(), name='save_consultation'),



]
