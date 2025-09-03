from django.contrib import admin

from .models import Course, Post, Student

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    autocomplete_fields = ['user']
    list_display = ['user','date_of_birth']
    list_per_page = 10
    search_fields = ['user__first_name__icontains','user__last_name__icontains']
    

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ['id', 'title','description','price']
    list_per_page = 10
    list_editable = ['price']
    search_fields = ['title','description']
    

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ['title','description','date_time']
    list_per_page = 10
    search_fields = ['title','description']
