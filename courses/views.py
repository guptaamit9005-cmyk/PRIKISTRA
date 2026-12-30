
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from django.utils import timezone

from .models import (
    Course,
    Lesson,
    Enrollment,
    LessonProgress,
)


# ======================================
# 1. COURSE LIST
# ======================================

def course_list(request):

    courses = Course.objects.filter(
        is_published=True
    )

    search = request.GET.get("q", "").strip()
    level = request.GET.get("level", "")

    if search:
        courses = courses.filter(
            title__icontains=search
        )

    if level in ["Beginner", "Intermediate", "Advanced"]:
        courses = courses.filter(level=level)

    context = {
        "courses": courses,
        "search": search,
        "selected_level": level,
    }

    return render(
        request,
        "courses/course_list.html",
        context
    )


# ======================================
# 2. COURSE DETAIL
# ======================================

def course_detail(request, slug):

    course = get_object_or_404(
        Course,
        slug=slug,
        is_published=True
    )

    modules = course.modules.prefetch_related(
        "lessons"
    ).all()

    is_enrolled = False
    completed_lesson_ids = set()

    if request.user.is_authenticated:

        is_enrolled = Enrollment.objects.filter(
            user=request.user,
            course=course
        ).exists()

        if is_enrolled:

            completed_lesson_ids = set(
                LessonProgress.objects.filter(
                    user=request.user,
                    is_completed=True,
                    lesson__module__course=course
                ).values_list(
                    "lesson_id",
                    flat=True
                )
            )

    total_lessons = Lesson.objects.filter(
        module__course=course,
        is_published=True
    ).count()

    completed_lessons = len(completed_lesson_ids)

    percentage = (
        round((completed_lessons / total_lessons) * 100)
        if total_lessons else 0
    )

    context = {
        "course": course,
        "modules": modules,
        "is_enrolled": is_enrolled,
        "completed_lesson_ids": completed_lesson_ids,
        "total_lessons": total_lessons,
        "completed_lessons": completed_lessons,
        "percentage": percentage,
    }

    return render(
        request,
        "courses/course_detail.html",
        context
    )


# ======================================
# 3. ENROLL IN COURSE
# ======================================

@login_required
@require_POST
def enroll_course(request, slug):

    course = get_object_or_404(
        Course,
        slug=slug,
        is_published=True
    )

    Enrollment.objects.get_or_create(
        user=request.user,
        course=course
    )

    return redirect(
        "course_detail",
        slug=course.slug
    )


# ======================================
# 4. LESSON DETAIL
# ======================================

@login_required
def lesson_detail(request, lesson_id):

    lesson = get_object_or_404(
        Lesson,
        id=lesson_id,
        is_published=True,
        module__course__is_published=True
    )

    course = lesson.module.course

    # Only enrolled students can access lessons
    is_enrolled = Enrollment.objects.filter(
        user=request.user,
        course=course
    ).exists()

    if not is_enrolled:
        return redirect(
            "course_detail",
            slug=course.slug
        )

    progress = LessonProgress.objects.filter(
        user=request.user,
        lesson=lesson
    ).first()

    context = {
        "lesson": lesson,
        "course": course,
        "progress": progress,
    }

    return render(
        request,
        "courses/lesson_detail.html",
        context
    )


# ======================================
# 5. MARK LESSON COMPLETE
# ======================================

@login_required
@require_POST
def complete_lesson(request, lesson_id):

    lesson = get_object_or_404(
        Lesson,
        id=lesson_id,
        is_published=True,
        module__course__is_published=True
    )

    course = lesson.module.course

    is_enrolled = Enrollment.objects.filter(
        user=request.user,
        course=course
    ).exists()

    if not is_enrolled:
        return redirect(
            "course_detail",
            slug=course.slug
        )

    progress, created = LessonProgress.objects.get_or_create(
        user=request.user,
        lesson=lesson
    )

    if progress.is_completed:
        progress.is_completed = False
        progress.completed_at = None
    else:
        progress.is_completed = True
        progress.completed_at = timezone.now()

    progress.save()

    return redirect(
        "lesson_detail",
        lesson_id=lesson.id
    )


# ======================================
# 6. MY ENROLLED COURSES
# ======================================

@login_required
def my_courses(request):

    enrollments = Enrollment.objects.filter(
        user=request.user,
        course__is_published=True
    ).select_related(
        "course"
    )

    course_progress = []

    for enrollment in enrollments:

        course = enrollment.course

        total_lessons = Lesson.objects.filter(
            module__course=course,
            is_published=True
        ).count()

        completed_lessons = LessonProgress.objects.filter(
            user=request.user,
            lesson__module__course=course,
            lesson__is_published=True,
            is_completed=True
        ).count()

        percentage = (
            round((completed_lessons / total_lessons) * 100)
            if total_lessons else 0
        )

        course_progress.append({
            "course": course,
            "total_lessons": total_lessons,
            "completed_lessons": completed_lessons,
            "percentage": percentage,
        })

    context = {
        "course_progress": course_progress,
    }

    return render(
        request,
        "courses/my_courses.html",
        context
    )
