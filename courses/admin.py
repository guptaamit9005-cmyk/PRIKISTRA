
from django.contrib import admin

from .models import (
    Course,
    Module,
    Lesson,
    Enrollment,
    LessonProgress
)


class LessonInline(admin.TabularInline):

    model = Lesson

    extra = 1

    fields = [
        "title",
        "video_url",
        "resource_url",
        "duration_minutes",
        "order",
        "is_published",
    ]


class ModuleInline(admin.StackedInline):

    model = Module

    extra = 1

    show_change_link = True


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):

    list_display = [
        "title",
        "instructor",
        "level",
        "is_published",
        "created_at",
    ]

    list_filter = [
        "level",
        "is_published",
    ]

    search_fields = [
        "title",
        "instructor",
    ]

    prepopulated_fields = {
        "slug": ("title",)
    }

    inlines = [ModuleInline]


@admin.register(Module)
class ModuleAdmin(admin.ModelAdmin):

    list_display = [
        "title",
        "course",
        "order",
    ]

    list_filter = ["course"]

    search_fields = ["title"]

    inlines = [LessonInline]


@admin.register(Lesson)
class LessonAdmin(admin.ModelAdmin):

    list_display = [
        "title",
        "module",
        "duration_minutes",
        "is_published",
    ]

    list_filter = [
        "is_published",
        "module__course",
    ]

    search_fields = ["title"]


@admin.register(Enrollment)
class EnrollmentAdmin(admin.ModelAdmin):

    list_display = [
        "user",
        "course",
        "enrolled_at",
    ]

    search_fields = [
        "user__username",
        "course__title",
    ]


@admin.register(LessonProgress)
class LessonProgressAdmin(admin.ModelAdmin):

    list_display = [
        "user",
        "lesson",
        "is_completed",
        "completed_at",
    ]

    list_filter = ["is_completed"]

    search_fields = [
        "user__username",
        "lesson__title",
    ]
