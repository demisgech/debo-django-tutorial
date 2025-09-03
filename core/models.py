from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    email = models.EmailField(unique=True)
    phone_number = models.CharField(max_length=25,null=True)
    
    def __str__(self) -> str:
        return f"{self.first_name} {self.last_name}"