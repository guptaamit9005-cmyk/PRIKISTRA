from django.db import models
from django.conf import settings
from django.utils.text import slugify
from django.utils import timezone


class BlogPost(models.Model):

    STATUS_CHOICES = [
        ("draft", "Draft"),
        ("published", "Published"),
    ]

    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="blog_posts"
    )

    title = models.CharField(max_length=250)

    slug = models.SlugField(
        max_length=280,
        unique=True,
        blank=True
    )

    category = models.CharField(
        max_length=100,
        blank=True
    )

    excerpt = models.CharField(
        max_length=350,
        blank=True
    )

    content = models.TextField()

    tags = models.CharField(
        max_length=300,
        blank=True
    )

    featured_image = models.URLField(
        blank=True
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="draft"
    )

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    published_at = models.DateTimeField(
        null=True,
        blank=True
    )

    class Meta:
        ordering = ["-published_at", "-created_at"]

    def save(self, *args, **kwargs):

        if not self.slug:

            base_slug = slugify(self.title) or "blog"
            new_slug = base_slug
            counter = 2

            while BlogPost.objects.filter(
                slug=new_slug
            ).exclude(pk=self.pk).exists():

                new_slug = f"{base_slug}-{counter}"
                counter += 1

            self.slug = new_slug

        if self.status == "published" and not self.published_at:
            self.published_at = timezone.now()

        elif self.status == "draft":
            self.published_at = None

        super().save(*args, **kwargs)

    def __str__(self):
        return self.title


# =====================================================
# BLOG COMMENTS
# =====================================================

class BlogComment(models.Model):

    post = models.ForeignKey(
        BlogPost,
        on_delete=models.CASCADE,
        related_name="comments"
    )

    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="blog_comments"
    )

    content = models.TextField(max_length=1000)

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["created_at"]

    def __str__(self):
        return f"Comment by {self.author} on {self.post}"


# =====================================================
# BLOG LIKES
# =====================================================

class BlogLike(models.Model):

    post = models.ForeignKey(
        BlogPost,
        on_delete=models.CASCADE,
        related_name="likes"
    )

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="blog_likes"
    )

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:

        constraints = [
            models.UniqueConstraint(
                fields=["post", "user"],
                name="unique_blog_like_per_user"
            )
        ]

    def __str__(self):
        return f"{self.user} likes {self.post}"