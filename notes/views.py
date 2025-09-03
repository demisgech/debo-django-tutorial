from django.http import HttpRequest, HttpResponse, JsonResponse
from django.shortcuts import render

# Create your views here.

def index(request:HttpRequest)->HttpResponse:
    notes = {
        "id":1,
        "title":"Note title",
        "description":"Description"
    }
    return JsonResponse(notes)