
from django.urls import path

from . import views
from . import catalog_views


urlpatterns = [

    # Existing roadmap listing
    path(
        "",
        views.roadmap_list,
        name="roadmap_list"
    ),

    # Existing roadmap progress
    path(
        "my-progress/",
        views.my_roadmap_progress,
        name="my_roadmap_progress"
    ),

    # Existing roadmap step progress
    path(
        "step/<int:step_id>/toggle/",
        views.toggle_roadmap_step,
        name="toggle_roadmap_step"
    ),

    # NEW: Career Roadmap Library
    # Keep these routes BEFORE the generic slug route.

    path(
        "library/",
        catalog_views.roadmap_catalog,
        name="roadmap_catalog"
    ),

    path(
        "library/<slug:slug>/",
        catalog_views.roadmap_catalog_detail,
        name="roadmap_catalog_detail"
    ),

    # Existing dynamic roadmap detail route
    # Always keep this LAST.
    path(
        "<slug:slug>/",
        views.roadmap_detail,
        name="roadmap_detail"
    ),

]

