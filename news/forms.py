from django import forms


class NewsForm(forms.Form):
    name = forms.CharField(min_length=5,max_length=10)
    email = forms.EmailField(max_length=50)