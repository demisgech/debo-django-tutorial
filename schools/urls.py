from django.urls import path, include

from .views import index, login_form, say_hello, user_list

urlpatterns = [
    path("",index),
    path("users/",user_list),
    path("hello/",say_hello),
    path("login/",login_form),
]
