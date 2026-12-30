from django.conf import settings
from django.db import models


class Profile(models.Model):
    ROLES = [
        ("student", "Student Developer"),
        ("pro", "Professional"),
        ("other", "Other"),
    ]

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="profile"
    )

    avatar = models.ImageField(upload_to="avatars/", blank=True)
    cover = models.ImageField(upload_to="covers/", blank=True)
    role = models.CharField(max_length=10, choices=ROLES, default="student")
    bio = models.CharField(max_length=200, blank=True)
    skills = models.CharField(max_length=300, blank=True)
    views = models.PositiveIntegerField(default=0)

    def __str__(self):
        return f"{self.user.username} Profile"

