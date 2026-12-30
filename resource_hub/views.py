
from django.shortcuts import render
from django.http import Http404
from django.db.models import Q, Count

from .models import Resource, ResourceCategory


def hub_home(request, hub):

    hub_choices = {
        "academic": "ACADEMIC",
        "gate": "GATE",
    }

    hub_code = hub_choices.get(hub.lower())

    if not hub_code:
        raise Http404("Resource hub not found")

    # Published resources
    all_resources = Resource.objects.filter(
        hub=hub_code,
        is_published=True
    ).select_related("category")

    # Active categories with published resource counts
    categories = ResourceCategory.objects.filter(
        hub=hub_code,
        is_active=True
    ).annotate(
        resource_count=Count(
            "resources",
            filter=Q(
                resources__hub=hub_code,
                resources__is_published=True
            )
        )
    )

    # Search and filters
    search_query = request.GET.get("q", "").strip()
    category_slug = request.GET.get("category", "")
    resource_type = request.GET.get("type", "")
    access = request.GET.get("access", "")

    resources = all_resources

    if category_slug:
        resources = resources.filter(
            category__slug=category_slug
        )

    if search_query:
        resources = resources.filter(
            Q(title__icontains=search_query) |
            Q(description__icontains=search_query) |
            Q(provider__icontains=search_query) |
            Q(category__name__icontains=search_query)
        )

    if resource_type:
        resources = resources.filter(
            resource_type=resource_type
        )

    if access:
        resources = resources.filter(
            access=access
        )

    # Featured and recommended resources
    featured_resources = all_resources.filter(
        is_featured=True
    )[:3]

    recommended_resources = all_resources.filter(
        is_recommended=True
    )[:3]

    # Overall statistics
    total_resources = all_resources.count()

    total_categories = categories.count()

    video_count = all_resources.filter(
        resource_type__in=["YOUTUBE", "VIDEO"]
    ).count()

    pdf_count = all_resources.filter(
        resource_type="PDF"
    ).count()

    context = {
        "hub": hub_code,

        "hub_name": (
            "Academic Ghazana"
            if hub_code == "ACADEMIC"
            else "GATE Ghazana"
        ),

        "categories": categories,
        "resources": resources,

        "featured_resources": featured_resources,
        "recommended_resources": recommended_resources,

        "total_resources": total_resources,
        "total_categories": total_categories,
        "video_count": video_count,
        "pdf_count": pdf_count,

        "search_query": search_query,
        "selected_category": category_slug,
        "selected_type": resource_type,
        "selected_access": access,

        "resource_types": Resource.TYPE_CHOICES,
        "access_choices": Resource.ACCESS_CHOICES,
    }

    return render(
        request,
        "resource_hub/hub_home.html",
        context
    )
