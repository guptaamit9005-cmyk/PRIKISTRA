
from django.conf import settings
from django.db import models
from django.utils.text import slugify


class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=120, unique=True, blank=True)
    description = models.TextField(blank=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name

    class Meta:
        ordering = ["id"]
        verbose_name_plural = "Categories"


class Sheet(models.Model):

    TRACK_CHOICES = [
        ("DSA", "DSA"),
        ("CORE_CS", "Core CS"),
        ("SYSTEM_DESIGN", "System Design"),
    ]

    SECTION_CHOICES = [
        ("START", "Write Your First Program"),
        ("LEARN", "Learn DSA"),
        ("REVISE", "Revise with FAQs"),
        ("CONCEPTS", "Revise Concepts"),
        ("TOPIC", "Master One Topic"),
        ("COMPANY", "Prepare for a Company"),
        ("FUNDAMENTALS", "Core Fundamentals"),
        ("ADVANCED", "Advanced Concepts"),
        ("LLD", "Low-Level Design"),
        ("HLD", "High-Level Design"),
        ("CASE_STUDIES", "Real-World Case Studies"),
        ("OTHER", "Other"),
    ]

    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=220, unique=True, blank=True)
    description = models.TextField(blank=True)

    track = models.CharField(
        max_length=20,
        choices=TRACK_CHOICES,
        default="DSA",
        db_index=True
    )

    section = models.CharField(
        max_length=20,
        choices=SECTION_CHOICES,
        default="LEARN",
        db_index=True
    )

    sort_order = models.PositiveIntegerField(default=0)

    categories = models.ManyToManyField(
        Category,
        related_name="sheets",
        blank=True
    )

    is_published = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    @property
    def total_questions(self):
        return self.questions.filter(is_active=True).count()

    def __str__(self):
        return self.title

    class Meta:
        ordering = ["sort_order", "id"]


class Question(models.Model):

    DIFFICULTY_CHOICES = [
        ("Easy", "Easy"),
        ("Medium", "Medium"),
        ("Hard", "Hard"),
    ]

    PLATFORM_CHOICES = [
        ("LeetCode", "LeetCode"),
        ("GeeksforGeeks", "GeeksforGeeks"),
        ("CodeStudio", "CodeStudio"),
        ("HackerRank", "HackerRank"),
        ("Other", "Other"),
    ]

    sheet = models.ForeignKey(
        Sheet,
        on_delete=models.CASCADE,
        related_name="questions"
    )

    category = models.ForeignKey(
        Category,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="questions"
    )

    title = models.CharField(max_length=250)
    description = models.TextField(blank=True)

    difficulty = models.CharField(
        max_length=10,
        choices=DIFFICULTY_CHOICES,
        default="Easy"
    )

    platform = models.CharField(
        max_length=30,
        choices=PLATFORM_CHOICES,
        default="LeetCode"
    )

    external_url = models.URLField(max_length=500)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.title

    class Meta:
        ordering = ["order", "id"]


class QuestionProgress(models.Model):

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="question_progress"
    )

    question = models.ForeignKey(
        Question,
        on_delete=models.CASCADE,
        related_name="student_progress"
    )

    is_solved = models.BooleanField(default=False)
    solved_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        unique_together = ("user", "question")
        ordering = ["-solved_at"]

    def __str__(self):
        return f"{self.user} - {self.question.title}"
