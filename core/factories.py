import factory
from factory import faker, django

from .models import User


class UserFactory(django.DjangoModelFactory):
    class Meta:
        model = User
    
    username = faker.Faker('user_name')
    first_name = faker.Faker('first_name')
    last_name = faker.Faker("last_name")
    email = faker.Faker('email')
    phone_number = faker.Faker('phone_number')
    password = faker.Faker('password')