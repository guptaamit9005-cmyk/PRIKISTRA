
from django.urls import path
from . import views

urlpatterns = [
    path("", views.compiler_home, name="compiler_home"),
    path("run/", views.run_code, name="run_code"),
]
