from django.http import HttpRequest, HttpResponse, JsonResponse
from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from rest_framework.request import Request

from .models import User


# Create your views here.

# def user_list(request:HttpRequest)->HttpResponse:
#     queryset = User.objects.all()
#     return render(request,"index.html",{"users": list(queryset)})

from .serializers import UserSerializer
@api_view(['GET', 'POST'])
def user_list(request:Request)->Response:
    if request.method == 'GET':
        queryset = User.objects.all()
        serializer = UserSerializer(queryset,many=True)
        return Response(data=serializer.data,status=status.HTTP_200_OK)
    
    elif request.method == 'POST':
        serializer = UserSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(data=serializer.errors,status=status.HTTP_400_BAD_REQUEST)  
        return Response(data=serializer.data,status=status.HTTP_201_CREATED)

@api_view(['GET', 'PUT', 'DELETE'])
def user_detail(request:Request)->Response:
    queryset = User.objects.all()
    return Response(queryset,status=status.HTTP_200_OK)
