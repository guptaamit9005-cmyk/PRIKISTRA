from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.shortcuts import render


# =====================================================
# HOMEPAGE / HOME PAGE
# =====================================================

def home_view(request):
    return render(request, "home.html")


# =====================================================
# MAIN URL PATTERNS
# =====================================================

urlpatterns = [

    # Main Home Page
    path("", home_view, name="home"),

    # Django Admin
    path("admin/", admin.site.urls),

    # Accounts
    path("accounts/", include("accounts.urls")),

    # Learning
    path("learning/", include("learning.urls")),

    # DSA Sheets
    path("sheets/", include("sheets.urls")),

    # Career Roadmaps
    path("roadmaps/", include("roadmaps.urls")),

    # Courses
    path("courses/", include("courses.urls")),

    # Academic Ghazana and GATE Ghazana
    path("", include("resource_hub.urls")),

    # Blogs
    path("blogs/", include("blogs.urls")),

    # Online Code Compiler
    path("compiler/", include("compiler.urls")),
]


# =====================================================
# MEDIA FILES
# =====================================================

if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT
    )