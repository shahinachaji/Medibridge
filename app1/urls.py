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

from app1 import views

app_name = "app1"

urlpatterns = [
    # path('admin/', admin.site.urls),
    path('',views.Home.as_view(),name='home'),
    path('about', views.About.as_view(), name='about'),

    # path('adminhome', views.Adminhome.as_view(), name='adminhome'),
    path('patienthome', views.Patienthome.as_view(), name='patienthome'),
    path('doctorhome', views.Doctorhome.as_view(), name='doctorhome'),

    path('adddepartment',views.Adddepartment.as_view(),name='adddepartment'),
    path('register', views.Register.as_view(), name='register'),
    path('verify', views.Otp_verify.as_view(), name='verify'),

    path('login/', views.Login.as_view(), name='login'),
    path('logout/', views.Logout.as_view(), name='logout'),


path("admindashboard/", views.Admin_dashboard.as_view(), name="admindashboard"),
path("admincheckin/<int:id>/", views.admincheckin, name="admincheckin"),


]
