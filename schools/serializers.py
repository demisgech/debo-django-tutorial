from rest_framework import serializers

from .models import Course


class CourseSerializer(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)
    title = serializers.CharField(max_length=255)
    description = serializers.CharField(max_length=2000)
    price = serializers.DecimalField(max_digits=10,decimal_places=2)
    
    def create(self, validated_data):
        course = Course(**validated_data)
        course.save()
        return course
    
    def update(self, instance, validated_data):
        instance.title = validated_data.get('title')
        instance.save()
        return instance