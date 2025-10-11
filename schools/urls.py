from django.urls import path, include

from .views import CourseDetail, CourseList, course_detail, course_list

urlpatterns = [
   # path("courses/",course_list),
   # path("courses/<int:id>/",course_detail),
   path("courses/",CourseList.as_view()),
   path("courses/<int:id>/",CourseDetail.as_view()),
]
