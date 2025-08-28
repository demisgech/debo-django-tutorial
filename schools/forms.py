from django import forms


class LoginForm(forms.Form):
    name = forms.CharField(max_length=20,min_length=5)
    email = forms.EmailField(max_length=50)
