from django.contrib import admin
from .models import Note

@admin.register(Note)
class NoteAdmin(admin.ModelAdmin):
    autocomplete_fields = ['user']
    list_display = ['title','description','user']
    list_per_page = 10
    search_fields = ['title']
    ordering = ['title']