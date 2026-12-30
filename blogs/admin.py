from django.contrib import admin

from .models import BlogPost, BlogComment, BlogLike


@admin.register(BlogPost)
class BlogPostAdmin(admin.ModelAdmin):

    list_display = (
        "title",
        "author",
        "category",
        "status",
        "published_at",
    )

    list_filter = (
        "status",
        "category",
        "created_at",
    )

    search_fields = (
        "title",
        "excerpt",
        "content",
        "tags",
    )

    prepopulated_fields = {
        "slug": ("title",)
    }

    readonly_fields = (
        "created_at",
        "updated_at",
    )

    list_per_page = 20


@admin.register(BlogComment)
class BlogCommentAdmin(admin.ModelAdmin):

    list_display = (
        "post",
        "author",
        "created_at",
    )

    search_fields = (
        "post__title",
        "author__username",
        "content",
    )

    list_filter = ("created_at",)


@admin.register(BlogLike)
class BlogLikeAdmin(admin.ModelAdmin):

    list_display = (
        "post",
        "user",
        "created_at",
    )

    search_fields = (
        "post__title",
        "user__username",
    )