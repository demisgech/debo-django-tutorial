from django.shortcuts import render
from django.http import (
    HttpRequest,
    HttpResponse,
    HttpResponseRedirect,
    JsonResponse
    )

from .forms import StudentForm, LoginForm
from .models import Post, Student, Course
from .factories import CourseFactory, PostFactory


# PostFactory.create_batch(100)
# Post.objects.all().delete()
# Course.objects.all().delete()
# CourseFactory.create_batch(200)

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
        # form = LoginForm(request.POST)
        form = StudentForm(request.POST)
        if form.is_valid():
            print(form.data)
            return HttpResponseRedirect("/thanks/")
    else:
        form = StudentForm()
    return render(request=request,template_name="login.html", context={"form": form})

# student = Student(first_name="Abebe",
#                   last_name="Kebede",
#                   email="abebe@domain.co
# m",
#                   date_of_birth="2000-11-10",
#                   phone_number='1234567')
# student.save()

