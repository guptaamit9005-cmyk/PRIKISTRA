
from django.contrib import admin
from .models import Resource, ResourceCategory


@admin.register(ResourceCategory)
class ResourceCategoryAdmin(admin.ModelAdmin):

    list_display = (
        "name",
        "hub",
        "sort_order",
        "is_active",
    )

    list_filter = ("hub", "is_active")

    search_fields = ("name", "description")

    prepopulated_fields = {"slug": ("name",)}

    ordering = ("hub", "sort_order", "name")


@admin.register(Resource)
class ResourceAdmin(admin.ModelAdmin):

    list_display = (
        "title",
        "hub",
        "category",
        "resource_type",
        "level",
        "access",
        "is_recommended",
        "is_published",
    )

    list_filter = (
        "hub",
        "category",
        "resource_type",
        "level",
        "access",
        "is_recommended",
        "is_published",
    )

    search_fields = (
        "title",
        "description",
        "provider",
    )

    prepopulated_fields = {"slug": ("title",)}

    list_editable = (
        "is_recommended",
        "is_published",
    )

    ordering = ("hub", "category", "sort_order")

    readonly_fields = ("created_at", "updated_at")

    fieldsets = (
        ("Resource Information", {
            "fields": (
                "hub",
                "category",
                "title",
                "slug",
                "description",
            )
        }),
        ("Resource Link", {
            "fields": (
                "resource_type",
                "url",
                "provider",
            )
        }),
        ("Resource Details", {
            "fields": (
                "level",
                "access",
                "sort_order",
            )
        }),
        ("Publishing Settings", {
            "fields": (
                "is_recommended",
                "is_featured",
                "is_published",
            )
        }),
        ("Timestamps", {
            "fields": (
                "created_at",
                "updated_at",
            ),
            "classes": ("collapse",),
        }),
    )
