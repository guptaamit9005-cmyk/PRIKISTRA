
from django.urls import path
from . import views

urlpatterns = [

    path(
        "",
        views.course_list,
        name="course_list"
    ),

    path(
        "my-courses/",
        views.my_courses,
        name="my_courses"
    ),

    path(
        "enroll/<slug:slug>/",
        views.enroll_course,
        name="enroll_course"
    ),

    path(
        "lesson/<int:lesson_id>/",
        views.lesson_detail,
        name="lesson_detail"
    ),

    path(
        "lesson/<int:lesson_id>/complete/",
        views.complete_lesson,
        name="complete_lesson"
    ),

    path(
        "<slug:slug>/",
        views.course_detail,
        name="course_detail"
    ),

]
