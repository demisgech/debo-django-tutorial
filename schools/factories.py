
import factory
from factory import django, faker
from core.factories import UserFactory
from .models import Course, Post, Student


class StudentFactory(django.DjangoModelFactory):
    class Meta:
        model = Student
    user  = factory.SubFactory(UserFactory)
    date_of_birth = faker.Faker('date_of_birth',minimum_age=18,maximum_age=60)


class CourseFactory(django.DjangoModelFactory):
    class Meta:
        model = Course
    
    title = faker.Faker('catch_phrase')
    description = faker.Faker('text')
    price = faker.Faker('pydecimal',left_digits=3,right_digits=2,positive=True)


class PostFactory(django.DjangoModelFactory):
    class Meta:
        model = Post
    
    title = faker.Faker("words")
    description = faker.Faker("sentence")
    user = factory.SubFactory(UserFactory)
    