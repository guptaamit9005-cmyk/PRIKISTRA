
from django.http import Http404
from django.shortcuts import render

from .catalog_data import ROADMAPS


def roadmap_catalog(request):
    query = request.GET.get("q", "").strip().lower()
    selected_category = request.GET.get("category", "").strip()

    roadmaps = ROADMAPS

    if selected_category:
        roadmaps = [
            roadmap for roadmap in roadmaps
            if roadmap["category"] == selected_category
        ]

    if query:
        roadmaps = [
            roadmap for roadmap in roadmaps
            if query in roadmap["title"].lower()
            or query in roadmap["description"].lower()
            or query in roadmap["category"].lower()
            or any(query in skill.lower() for skill in roadmap["skills"])
        ]

    categories = sorted({
        roadmap["category"] for roadmap in ROADMAPS
    })

    context = {
        "roadmaps": roadmaps,
        "categories": categories,
        "search_query": request.GET.get("q", ""),
        "selected_category": selected_category,
        "total_roadmaps": len(ROADMAPS),
    }

    return render(
        request,
        "roadmaps/roadmap_catalog.html",
        context
    )


def roadmap_catalog_detail(request, slug):
    roadmap = next(
        (item for item in ROADMAPS if item["slug"] == slug),
        None
    )

    if roadmap is None:
        raise Http404("Roadmap not found")

    return render(
        request,
        "roadmaps/roadmap_catalog_detail.html",
        {"roadmap": roadmap}
    )
