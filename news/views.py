from django.http import HttpRequest, HttpResponse, JsonResponse
from django.shortcuts import render

from .forms import NewsForm

def index(request:HttpRequest)->HttpResponse:
    news_form = NewsForm()
    return render(request=request,template_name="index.html",context={"name":"Kebede","form":news_form})
    