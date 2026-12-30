from django.contrib import admin
from .models import Category, Sheet, Question, QuestionProgress


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "slug")
    search_fields = ("name",)
    prepopulated_fields = {"slug": ("name",)}


class QuestionInline(admin.TabularInline):
    model = Question
    extra = 0
    fields = (
        "title",
        "category",
        "difficulty",
        "platform",
        "external_url",
        "order",
        "is_active",
    )


@admin.register(Sheet)
class SheetAdmin(admin.ModelAdmin):
    list_display = ("title", "is_published", "created_at")
    list_filter = ("is_published", "categories")
    search_fields = ("title", "description")
    prepopulated_fields = {"slug": ("title",)}
    filter_horizontal = ("categories",)
    inlines = [QuestionInline]


@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "sheet",
        "category",
        "difficulty",
        "platform",
        "is_active",
    )

    list_filter = (
        "difficulty",
        "platform",
        "category",
        "is_active",
    )

    search_fields = ("title", "description")
    list_editable = ("is_active", "difficulty")
    ordering = ("sheet", "order")


@admin.register(QuestionProgress)
class QuestionProgressAdmin(admin.ModelAdmin):
    list_display = ("user", "question", "is_solved", "solved_at")
    list_filter = ("is_solved",)
    search_fields = ("user__username", "question__title")