
from django import forms
from app1.models import Department,CustomUser
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User



class AdddepartmentForm(forms.ModelForm):
    class Meta:
        model=Department
        fields="__all__"



# class RegisterForm(UserCreationForm):
#     values = (('Doctor', 'Doctor'), ('Patient', 'Patient'))
#     role = forms.ChoiceField(choices=values)
#     class Meta:
#         model =CustomUser
#         fields = ['username', 'password1', 'password2', 'email','role']


class RegisterForm(UserCreationForm):
    ROLE_CHOICES = (
        ('Doctor', 'Doctor'),
        ('Patient', 'Patient'),
    )

    role = forms.ChoiceField(choices=ROLE_CHOICES)
    doctor_registration_number = forms.CharField(required=False)

    class Meta:
        model = CustomUser
        fields = ['username', 'password1', 'password2','phone', 'email', 'role', 'doctor_registration_number']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        # Hide the field initially
        self.fields['doctor_registration_number'].widget = forms.HiddenInput()

        # When form is submitted and role = Doctor → show field
        if self.data.get('role') == 'Doctor':
            self.fields['doctor_registration_number'].widget = forms.TextInput()
            self.fields['doctor_registration_number'].required = True


class LoginForm(forms.Form):
    username = forms.CharField(label="Username")
    password = forms.CharField(widget=forms.PasswordInput, label="Password")