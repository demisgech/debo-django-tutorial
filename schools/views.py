from django.shortcuts import render
from django.http import (
    HttpRequest,
    HttpResponse,
    HttpResponseRedirect,
    JsonResponse
    )

from .forms import LoginForm


def index(request:HttpRequest)->HttpResponse:
    page = {
        "id":1,
        "name":"Homepage"
    }
    return JsonResponse(page)


def user_list(request:HttpRequest)->HttpResponse:
    user = {
        "id": 1,
        "name": "Kebede"
    }
    return JsonResponse(user)


def say_hello(request:HttpRequest)->HttpResponse:
    
    return render(request=request,template_name="index.html",context={"name":"Yohannis"})
    

def login_form(request:HttpRequest)->HttpResponse:
    
    if request.method == "POST":
        form = LoginForm(request.POST)
        if form.is_valid():
            print(form.data)
            return HttpResponseRedirect("/thanks/")
    else:
        form = LoginForm()
    return render(request=request,template_name="login.html", context={"form": form})