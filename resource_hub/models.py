
from django.db import models
from django.utils.text import slugify


class ResourceCategory(models.Model):

    HUB_CHOICES = [
        ("ACADEMIC", "Academic Ghazana"),
        ("GATE", "GATE Ghazana"),
    ]

    hub = models.CharField(
        max_length=20,
        choices=HUB_CHOICES,
        db_index=True
    )

    name = models.CharField(max_length=120)
    slug = models.SlugField(max_length=140, blank=True)
    description = models.TextField(blank=True)
    sort_order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["sort_order", "name"]
        verbose_name_plural = "Resource Categories"
        constraints = [
            models.UniqueConstraint(
                fields=["hub", "name"],
                name="unique_resource_category_per_hub"
            )
        ]

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.get_hub_display()} - {self.name}"


class Resource(models.Model):

    HUB_CHOICES = [
        ("ACADEMIC", "Academic Ghazana"),
        ("GATE", "GATE Ghazana"),
    ]

    TYPE_CHOICES = [
        ("YOUTUBE", "YouTube Playlist"),
        ("VIDEO", "YouTube Video"),
        ("WEBSITE", "Website"),
        ("PDF", "PDF / Notes"),
        ("COURSE", "Online Course"),
        ("PRACTICE", "Practice Platform"),
        ("BOOK", "Book"),
        ("OTHER", "Other"),
    ]

    LEVEL_CHOICES = [
        ("BEGINNER", "Beginner"),
        ("INTERMEDIATE", "Intermediate"),
        ("ADVANCED", "Advanced"),
        ("ALL", "All Levels"),
    ]

    ACCESS_CHOICES = [
        ("FREE", "Free"),
        ("PAID", "Paid"),
        ("FREEMIUM", "Freemium"),
    ]

    hub = models.CharField(
        max_length=20,
        choices=HUB_CHOICES,
        db_index=True
    )

    category = models.ForeignKey(
        ResourceCategory,
        on_delete=models.CASCADE,
        related_name="resources"
    )

    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=220, blank=True)

    description = models.TextField(blank=True)

    resource_type = models.CharField(
        max_length=20,
        choices=TYPE_CHOICES,
        default="WEBSITE"
    )

    url = models.URLField(max_length=1000)

    level = models.CharField(
        max_length=20,
        choices=LEVEL_CHOICES,
        default="ALL"
    )

    access = models.CharField(
        max_length=20,
        choices=ACCESS_CHOICES,
        default="FREE"
    )

    provider = models.CharField(
        max_length=120,
        blank=True,
        help_text="Example: YouTube, NPTEL, Coursera"
    )

    is_recommended = models.BooleanField(default=False)
    is_featured = models.BooleanField(default=False)
    is_published = models.BooleanField(default=False)

    sort_order = models.PositiveIntegerField(default=0)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["sort_order", "-created_at"]

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)

        if self.category_id:
            if self.category.hub != self.hub:
                raise ValueError(
                    "Resource category must belong to the selected hub."
                )

        super().save(*args, **kwargs)

    def __str__(self):
        return self.title
