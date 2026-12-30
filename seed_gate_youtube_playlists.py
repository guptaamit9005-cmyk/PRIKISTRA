
from django.db import transaction
from resource_hub.models import Resource, ResourceCategory

HUB = "GATE"

# ==========================================
# CREATE YOUTUBE PLAYLIST CATEGORY
# ==========================================

category, created = ResourceCategory.objects.get_or_create(
    hub=HUB,
    name="YouTube Playlists",
    defaults={
        "description": "Free subject-wise YouTube video playlists for GATE CSE preparation.",
        "sort_order": 6,
        "is_active": True,
    }
)

category.description = (
    "Free subject-wise YouTube video playlists "
    "for GATE CSE preparation."
)
category.sort_order = 6
category.is_active = True
category.save()

# ==========================================
# GATE CSE YOUTUBE PLAYLISTS
# ==========================================

playlists = [
    {
        "title": "Programming in C - Complete Playlist",
        "url": "https://www.youtube.com/playlist?list=PLxCzCOWd7aiGmiGl_DOuRMJYG8tOVuapB",
        "sort_order": 1,
    },
    {
        "title": "Data Structures - Complete Playlist",
        "url": "https://www.youtube.com/playlist?list=PLxCzCOWd7aiEwaANNt3OqJPVIxwp2ebiT",
        "sort_order": 2,
    },
    {
        "title": "Design and Analysis of Algorithms",
        "url": "https://www.youtube.com/playlist?list=PLxCzCOWd7aiHcmS4i14bI0VrMbZTUvlTa",
        "sort_order": 3,
    },
    {
        "title": "Discrete Mathematics",
        "url": "https://www.youtube.com/playlist?list=PLxCzCOWd7aiH2wwES9vPWsEL6ipTaUSl3",
        "sort_order": 4,
    },
    {
        "title": "Digital Logic - Complete Playlist",
        "url": "https://www.youtube.com/playlist?list=PLxCzCOWd7aiGmXg4NoX6R31AsC5LeCPHe",
        "sort_order": 5,
    },
    {
        "title": "Computer Organization and Architecture",
        "url": "https://www.youtube.com/playlist?list=PLxCzCOWd7aiHMonh3G6QNKq53C6oNXGrX",
        "sort_order": 6,
    },
    {
        "title": "Theory of Computation (TOC)",
        "url": "https://www.youtube.com/playlist?list=PLxCzCOWd7aiFM9Lj5G9G_76adtyb4ef7i",
        "sort_order": 7,
    },
    {
        "title": "Compiler Design",
        "url": "https://www.youtube.com/playlist?list=PLxCzCOWd7aiEKtKSIHYusizkESC42diyc",
        "sort_order": 8,
    },
    {
        "title": "Database Management System (DBMS)",
        "url": "https://www.youtube.com/playlist?list=PLxCzCOWd7aiFAN6I8CuViBuCdJgiOkT2Y",
        "sort_order": 9,
    },
    {
        "title": "Operating System (OS)",
        "url": "https://www.youtube.com/playlist?list=PLxCzCOWd7aiGz9donHRrE9I3Mwn6XdP8p",
        "sort_order": 10,
    },
    {
        "title": "Computer Networks (CN)",
        "url": "https://www.youtube.com/playlist?list=PLxCzCOWd7aiGFBD2-2joCpWOLUrDLvVV_",
        "sort_order": 11,
    },
    {
        "title": "Graph Theory",
        "url": "https://www.youtube.com/playlist?list=PLxCzCOWd7aiG0M5FqjyoqB20Edk0tyzVt",
        "sort_order": 12,
    },
]

# ==========================================
# SAVE PLAYLISTS
# ==========================================

with transaction.atomic():

    for item in playlists:

        resource, created = Resource.objects.update_or_create(
            hub=HUB,
            title=item["title"],
            defaults={
                "category": category,
                "description": (
                    "Free Gate Smashers YouTube playlist "
                    "for GATE Computer Science preparation. "
                    "Check the official GATE syllabus to "
                    "select relevant topics."
                ),
                "resource_type": "YOUTUBE",
                "url": item["url"],
                "level": "ALL",
                "access": "FREE",
                "provider": "Gate Smashers",
                "is_recommended": True,
                "is_featured": item["sort_order"] <= 4,
                "is_published": True,
                "sort_order": item["sort_order"],
            }
        )

        print(
            "Created:" if created else "Updated:",
            resource.title
        )

# ==========================================
# FINAL DATABASE REPORT
# ==========================================

print("\n========== YOUTUBE PLAYLIST RESULT ==========")

print(
    "Playlist category:",
    ResourceCategory.objects.filter(
        hub=HUB,
        name="YouTube Playlists"
    ).count()
)

print(
    "Total YouTube playlists:",
    Resource.objects.filter(
        hub=HUB,
        category=category,
        resource_type="YOUTUBE"
    ).count()
)

print(
    "Published playlists:",
    Resource.objects.filter(
        hub=HUB,
        category=category,
        resource_type="YOUTUBE",
        is_published=True
    ).count()
)

print("=============================================")
