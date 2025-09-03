from django import forms

from .models import Student


class LoginForm(forms.Form):
    name = forms.CharField(max_length=20,min_length=5)
    email = forms.EmailField(max_length=50)


class StudentForm(forms.ModelForm): ...
#     class Meta:
#         model = Student
#         fields = ['first_name', 'last_name','email','date_of_birth']
