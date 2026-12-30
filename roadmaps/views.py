
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from django.utils import timezone

from .models import Roadmap, RoadmapStep, RoadmapProgress


# ======================================
# 1. ALL PUBLISHED ROADMAPS
# ======================================

def roadmap_list(request):

    roadmaps = Roadmap.objects.filter(
        is_published=True
    )

    search = request.GET.get("q", "").strip()
    level = request.GET.get("level", "")

    if search:
        roadmaps = roadmaps.filter(
            title__icontains=search
        )

    if level in ["Beginner", "Intermediate", "Advanced"]:
        roadmaps = roadmaps.filter(level=level)

    context = {
        "roadmaps": roadmaps,
        "search": search,
        "selected_level": level,
    }

    return render(
        request,
        "roadmaps/roadmap_list.html",
        context
    )


# ======================================
# 2. ROADMAP DETAIL
# ======================================

def roadmap_detail(request, slug):

    roadmap = get_object_or_404(
        Roadmap,
        slug=slug,
        is_published=True
    )

    steps = roadmap.steps.all()

    completed_step_ids = set()

    if request.user.is_authenticated:

        completed_step_ids = set(
            RoadmapProgress.objects.filter(
                user=request.user,
                is_completed=True,
                step__in=steps
            ).values_list(
                "step_id",
                flat=True
            )
        )

    total_steps = steps.count()
    completed_steps = len(completed_step_ids)

    percentage = (
        round((completed_steps / total_steps) * 100)
        if total_steps else 0
    )

    context = {
        "roadmap": roadmap,
        "steps": steps,
        "completed_step_ids": completed_step_ids,
        "total_steps": total_steps,
        "completed_steps": completed_steps,
        "percentage": percentage,
    }

    return render(
        request,
        "roadmaps/roadmap_detail.html",
        context
    )


# ======================================
# 3. MARK STEP COMPLETE / INCOMPLETE
# ======================================

@login_required
@require_POST
def toggle_roadmap_step(request, step_id):

    step = get_object_or_404(
        RoadmapStep,
        id=step_id,
        roadmap__is_published=True
    )

    progress, created = RoadmapProgress.objects.get_or_create(
        user=request.user,
        step=step
    )

    if progress.is_completed:

        progress.is_completed = False
        progress.completed_at = None

    else:

        progress.is_completed = True
        progress.completed_at = timezone.now()

    progress.save()

    return redirect(
        "roadmap_detail",
        slug=step.roadmap.slug
    )


# ======================================
# 4. STUDENT ROADMAP PROGRESS
# ======================================

@login_required
def my_roadmap_progress(request):

    roadmaps = Roadmap.objects.filter(
        is_published=True
    )

    roadmap_progress = []

    for roadmap in roadmaps:

        total_steps = roadmap.steps.count()

        completed_steps = RoadmapProgress.objects.filter(
            user=request.user,
            step__roadmap=roadmap,
            is_completed=True
        ).count()

        percentage = (
            round((completed_steps / total_steps) * 100)
            if total_steps else 0
        )

        roadmap_progress.append({
            "roadmap": roadmap,
            "total_steps": total_steps,
            "completed_steps": completed_steps,
            "percentage": percentage,
        })

    context = {
        "roadmap_progress": roadmap_progress,
    }

    return render(
        request,
        "roadmaps/my_progress.html",
        context
    )
