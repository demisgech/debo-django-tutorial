from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin


from .models import User

admin.site.site_header = "School Administration"

@admin.register(User)
class UserAdmin(BaseUserAdmin):
    list_display = ['username','id','first_name','last_name','email','is_staff']
    list_per_page = 10
    add_fieldsets = (
        (
            None,
            {
                "classes": ("wide",),
                "fields": ("username", 'email',"usable_password", "password1", "password2"),
            },
        ),
    )
    