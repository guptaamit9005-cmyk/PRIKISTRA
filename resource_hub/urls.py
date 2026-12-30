
from django.urls import path
from . import views

urlpatterns = [
    path(
        "academic-ghazana/",
        views.hub_home,
        {"hub": "academic"},
        name="academic_ghazana"
    ),

    path(
        "gate-ghazana/",
        views.hub_home,
        {"hub": "gate"},
        name="gate_ghazana"
    ),
]
