
from django.urls import path
from . import views

app_name = "blogs"

urlpatterns = [
    path("", views.blog_list, name="blog_list"),

    path("create/", views.create_blog, name="create_blog"),

    path("my-blogs/", views.my_blogs, name="my_blogs"),

    path("edit/<slug:slug>/", views.edit_blog, name="edit_blog"),

    path("delete/<slug:slug>/", views.delete_blog, name="delete_blog"),

    path("<slug:slug>/comment/", views.add_comment, name="add_comment"),

    path("<slug:slug>/like/", views.toggle_blog_like, name="toggle_blog_like"),

    path("<slug:slug>/", views.blog_detail, name="blog_detail"),
]

