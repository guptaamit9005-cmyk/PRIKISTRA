
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from django.db.models import Q
from django.views.decorators.http import require_POST

from .models import BlogPost, BlogComment, BlogLike


# =====================================================
# STATUS HELPER
# =====================================================

def normalize_status(value):
    value = (value or "").strip().lower()

    if value == "published":
        return "published"

    return "draft"


# =====================================================
# BLOG LIST
# =====================================================

def blog_list(request):

    posts = (
        BlogPost.objects
        .filter(status="published")
        .select_related("author")
        .order_by("-published_at", "-created_at")
    )

    query = request.GET.get("q", "").strip()
    category = request.GET.get("category", "").strip()

    if query:
        posts = posts.filter(
            Q(title__icontains=query) |
            Q(content__icontains=query) |
            Q(excerpt__icontains=query) |
            Q(tags__icontains=query)
        )

    if category:
        posts = posts.filter(category__iexact=category)

    categories = (
        BlogPost.objects
        .filter(status="published")
        .exclude(category="")
        .values_list("category", flat=True)
        .distinct()
    )

    return render(
        request,
        "blogs/blog_list.html",
        {
            "posts": posts,
            "categories": categories,
            "query": query,
            "selected_category": category,
        }
    )


# =====================================================
# BLOG DETAIL
# =====================================================

def blog_detail(request, slug):

    post = get_object_or_404(
        BlogPost.objects.select_related("author"),
        slug=slug,
        status="published"
    )

    comments = (
        post.comments
        .select_related("author")
        .order_by("-created_at")
    )

    is_liked = False

    if request.user.is_authenticated:
        is_liked = BlogLike.objects.filter(
            post=post,
            user=request.user
        ).exists()

    return render(
        request,
        "blogs/blog_detail.html",
        {
            "post": post,
            "comments": comments,
            "is_liked": is_liked,
            "like_count": post.likes.count(),
        }
    )


# =====================================================
# CREATE BLOG
# =====================================================

@login_required
def create_blog(request):

    if request.method == "POST":

        title = request.POST.get("title", "").strip()
        excerpt = request.POST.get("excerpt", "").strip()
        content = request.POST.get("content", "").strip()
        category = request.POST.get("category", "").strip()
        tags = request.POST.get("tags", "").strip()
        featured_image = request.POST.get(
            "featured_image", ""
        ).strip()

        status = normalize_status(
            request.POST.get("status")
        )

        if not title or not content:

            messages.error(
                request,
                "Title and content are required."
            )

            return render(
                request,
                "blogs/create_blog.html"
            )

        post = BlogPost.objects.create(
            author=request.user,
            title=title,
            excerpt=excerpt,
            content=content,
            category=category,
            tags=tags,
            featured_image=featured_image,
            status=status,
            published_at=(
                timezone.now()
                if status == "published"
                else None
            )
        )

        messages.success(
            request,
            "Your article has been created successfully."
        )

        if post.status == "published":
            return redirect(
                "blogs:blog_detail",
                slug=post.slug
            )

        return redirect("blogs:my_blogs")

    return render(
        request,
        "blogs/create_blog.html"
    )


# =====================================================
# EDIT BLOG
# =====================================================

@login_required
def edit_blog(request, slug):

    post = get_object_or_404(
        BlogPost,
        slug=slug,
        author=request.user
    )

    if request.method == "POST":

        title = request.POST.get("title", "").strip()
        excerpt = request.POST.get("excerpt", "").strip()
        content = request.POST.get("content", "").strip()
        category = request.POST.get("category", "").strip()
        tags = request.POST.get("tags", "").strip()

        featured_image = request.POST.get(
            "featured_image", ""
        ).strip()

        new_status = normalize_status(
            request.POST.get("status")
        )

        if not title or not content:

            messages.error(
                request,
                "Title and content are required."
            )

        else:

            old_status = post.status

            post.title = title
            post.excerpt = excerpt
            post.content = content
            post.category = category
            post.tags = tags
            post.featured_image = featured_image
            post.status = new_status

            if (
                new_status == "published"
                and old_status != "published"
            ):
                post.published_at = timezone.now()

            elif new_status == "draft":
                post.published_at = None

            post.save()

            messages.success(
                request,
                "Article updated successfully."
            )

            return redirect("blogs:my_blogs")

    return render(
        request,
        "blogs/create_blog.html",
        {
            "post": post,
            "edit_mode": True
        }
    )


# =====================================================
# DELETE BLOG
# =====================================================

@login_required
@require_POST
def delete_blog(request, slug):

    post = get_object_or_404(
        BlogPost,
        slug=slug,
        author=request.user
    )

    post.delete()

    messages.success(
        request,
        "Article deleted successfully."
    )

    return redirect("blogs:my_blogs")


# =====================================================
# ADD COMMENT
# =====================================================

@login_required
@require_POST
def add_comment(request, slug):

    post = get_object_or_404(
        BlogPost,
        slug=slug,
        status="published"
    )

    content = request.POST.get("content", "").strip()

    if content and len(content) <= 1000:

        BlogComment.objects.create(
            post=post,
            author=request.user,
            content=content
        )

        messages.success(
            request,
            "Comment added successfully."
        )

    else:

        messages.error(
            request,
            "Please enter a valid comment."
        )

    return redirect(
        "blogs:blog_detail",
        slug=slug
    )


# =====================================================
# LIKE / UNLIKE BLOG
# =====================================================

@login_required
@require_POST
def toggle_blog_like(request, slug):

    post = get_object_or_404(
        BlogPost,
        slug=slug,
        status="published"
    )

    like, created = BlogLike.objects.get_or_create(
        post=post,
        user=request.user
    )

    if not created:
        like.delete()

    return redirect(
        "blogs:blog_detail",
        slug=slug
    )


# =====================================================
# MY BLOGS
# =====================================================

@login_required
def my_blogs(request):

    posts = (
        BlogPost.objects
        .filter(author=request.user)
        .order_by("-updated_at")
    )

    return render(
        request,
        "blogs/my_blogs.html",
        {
            "posts": posts
        }
    )
