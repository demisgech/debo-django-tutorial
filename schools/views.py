from django.http import (
    HttpRequest,
    JsonResponse
    )

from django.shortcuts import get_object_or_404
from rest_framework.request import Request
from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework import status
from rest_framework.views import APIView


from .models import Course
from .serializers import CourseSerializer


# PostFactory.create_batch(100)
# Post.objects.all().delete()
# Course.objects.all().delete()
# CourseFactory.create_batch(200)

# class based view

class CourseList(APIView):
    
    def get(self,request:Request)->Response:
        queryset = Course.objects.all()
        serializer = CourseSerializer(queryset,many=True)
        return Response(data=serializer.data,status=status.HTTP_200_OK)
    
    def post(self,request:Request)->Response:
        serializer = CourseSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(data=serializer.data,status=status.HTTP_201_CREATED)


class CourseDetail(APIView):
    def get(self,request:Request,id:int)->Response:
        course = get_object_or_404(Course,pk=id)
        serializer = CourseSerializer(course)
        return Response(data=serializer.data,status=status.HTTP_200_OK)
    
    def put(self,request:Request,id:int)->Response:
        course = get_object_or_404(Course,pk=id)
        serializer = CourseSerializer(course,data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(data=serializer.data,status=status.HTTP_200_OK)
    
    def delete(self,request:Request,id:int)->Response:
        course = get_object_or_404(Course,pk=id)
        course.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

# Function based view(controller)

@api_view(['GET','POST'])
def course_list(request:Request)->Response:
    if request.method == 'GET':
        queryset = Course.objects.all()
        serializer = CourseSerializer(queryset,many=True)
        return Response(data=serializer.data,status=status.HTTP_200_OK)
    
    elif request.method == "POST":
        serializer = CourseSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(data=serializer.data,status=status.HTTP_201_CREATED)


@api_view(['GET','PUT','DELETE'])
def course_detail(request:Request,id:int):
    # try:
    #     course = Course.objects.get(id=id)
    #     serializer = CourseSerializer(course)
    #     return Response(data=serializer.data)
    # except Course.DoesNotExist:
    #    return Response({"error":f"Course doesn't exist with ID of {id}"},status=status.HTTP_400_BAD_REQUEST)
    
    course = get_object_or_404(Course,pk=id)
    if request.method == "GET":
        serializer = CourseSerializer(course)
        return Response(data=serializer.data,status=status.HTTP_200_OK)
    elif request.method == "PUT":
        serializer = CourseSerializer(course,data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(data=serializer.data,status=status.HTTP_200_OK)
    elif request.method == "DELETE":
        course.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
    