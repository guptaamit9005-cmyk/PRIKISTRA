
from django.db import models
from django.contrib.auth.models import User
from django.utils.text import slugify


class Roadmap(models.Model):

    LEVEL_CHOICES = [
        ("Beginner", "Beginner"),
        ("Intermediate", "Intermediate"),
        ("Advanced", "Advanced"),
    ]

    title = models.CharField(max_length=200)

    slug = models.SlugField(
        max_length=220,
        unique=True,
        blank=True
    )

    target_role = models.CharField(
        max_length=150,
        blank=True
    )

    description = models.TextField()

    level = models.CharField(
        max_length=20,
        choices=LEVEL_CHOICES,
        default="Beginner"
    )

    duration = models.CharField(
        max_length=100,
        blank=True
    )

    is_published = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)

        super().save(*args, **kwargs)

    def __str__(self):
        return self.title


class RoadmapStep(models.Model):

    roadmap = models.ForeignKey(
        Roadmap,
        on_delete=models.CASCADE,
        related_name="steps"
    )

    title = models.CharField(max_length=200)

    description = models.TextField(blank=True)

    resource_url = models.URLField(
        max_length=500,
        blank=True
    )

    order = models.PositiveIntegerField(default=0)

    estimated_hours = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self):
        return f"{self.roadmap.title} - {self.title}"


class RoadmapProgress(models.Model):

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="roadmap_progress"
    )

    step = models.ForeignKey(
        RoadmapStep,
        on_delete=models.CASCADE,
        related_name="student_progress"
    )

    is_completed = models.BooleanField(default=False)

    completed_at = models.DateTimeField(
        null=True,
        blank=True
    )

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["user", "step"],
                name="unique_user_roadmap_step"
            )
        ]

    def __str__(self):
        return f"{self.user.username} - {self.step.title}"
