from django.urls import path
from . import views

urlpatterns = [
    path("", views.sheet_list, name="sheet_list"),

    path(
        "progress/",
        views.progress_dashboard,
        name="progress_dashboard"
    ),

    path(
        "progress/<int:question_id>/",
        views.toggle_question_progress,
        name="toggle_question_progress"
    ),

    path(
        "<slug:slug>/",
        views.sheet_detail,
        name="sheet_detail"
    ),
]