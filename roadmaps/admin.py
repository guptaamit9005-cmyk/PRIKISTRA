
from django.contrib import admin
from .models import Roadmap, RoadmapStep, RoadmapProgress


class RoadmapStepInline(admin.TabularInline):

    model = RoadmapStep

    extra = 1

    fields = [
        "title",
        "description",
        "resource_url",
        "order",
        "estimated_hours",
    ]

    ordering = ["order"]


@admin.register(Roadmap)
class RoadmapAdmin(admin.ModelAdmin):

    list_display = [
        "title",
        "target_role",
        "level",
        "duration",
        "is_published",
    ]

    list_filter = [
        "level",
        "is_published",
    ]

    search_fields = [
        "title",
        "target_role",
    ]

    prepopulated_fields = {
        "slug": ("title",)
    }

    inlines = [RoadmapStepInline]


@admin.register(RoadmapStep)
class RoadmapStepAdmin(admin.ModelAdmin):

    list_display = [
        "title",
        "roadmap",
        "order",
        "estimated_hours",
    ]

    list_filter = ["roadmap"]

    search_fields = ["title"]


@admin.register(RoadmapProgress)
class RoadmapProgressAdmin(admin.ModelAdmin):

    list_display = [
        "user",
        "step",
        "is_completed",
        "completed_at",
    ]

    list_filter = ["is_completed"]

    search_fields = [
        "user__username",
        "step__title",
    ]
