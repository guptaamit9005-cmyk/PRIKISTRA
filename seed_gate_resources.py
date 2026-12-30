
from django.db import transaction
from resource_hub.models import Resource, ResourceCategory

HUB = "GATE"

# ==========================================
# GATE CSE CATEGORIES
# ==========================================

categories_data = [
    {
        "name": "Official GATE Resources",
        "description": "Official syllabus, exam pattern and notifications.",
        "order": 1,
    },
    {
        "name": "Previous Year Questions",
        "description": "Previous year GATE papers and question solutions.",
        "order": 2,
    },
    {
        "name": "Mock Tests",
        "description": "Practice GATE computer-based mock tests.",
        "order": 3,
    },
    {
        "name": "Subject-wise Preparation",
        "description": "Computer Science subjects and practice resources.",
        "order": 4,
    },
    {
        "name": "Courses and Learning",
        "description": "Online courses and structured learning material.",
        "order": 5,
    },
]

resources_data = [
    {
        "title": "GATE 2027 Official CSE Syllabus",
        "description": "Check the updated official GATE Computer Science and Information Technology syllabus.",
        "category": "Official GATE Resources",
        "type": "WEBSITE",
        "url": "https://gate2027.iitm.ac.in/exam_papers_and_syllabus",
        "provider": "IIT Madras",
        "level": "ALL",
        "access": "FREE",
        "recommended": True,
        "featured": True,
    },
    {
        "title": "GATE 2027 Exam Pattern",
        "description": "Understand the examination structure, question types, marking scheme and exam duration.",
        "category": "Official GATE Resources",
        "type": "WEBSITE",
        "url": "https://gate2027.iitm.ac.in/question_paper_pattern",
        "provider": "IIT Madras",
        "level": "BEGINNER",
        "access": "FREE",
        "recommended": True,
        "featured": True,
    },
    {
        "title": "GATE Previous Year Question Papers",
        "description": "Download official GATE question papers and answer keys from previous years.",
        "category": "Previous Year Questions",
        "type": "WEBSITE",
        "url": "https://gate2027.iitm.ac.in/download",
        "provider": "IIT Madras",
        "level": "ALL",
        "access": "FREE",
        "recommended": True,
        "featured": True,
    },
    {
        "title": "GATE CSE Previous Year Questions",
        "description": "Explore GATE Computer Science questions, solutions and discussions.",
        "category": "Previous Year Questions",
        "type": "PRACTICE",
        "url": "https://gateoverflow.in/",
        "provider": "GateOverflow",
        "level": "INTERMEDIATE",
        "access": "FREE",
        "recommended": True,
        "featured": True,
    },
    {
        "title": "GATE 2027 Official Mock Tests",
        "description": "Practice using the official computer-based examination interface. Select CS-1 or CS-2.",
        "category": "Mock Tests",
        "type": "PRACTICE",
        "url": "https://gate2027.iitm.ac.in/mock_test_links",
        "provider": "IIT Madras",
        "level": "ALL",
        "access": "FREE",
        "recommended": True,
        "featured": True,
    },
    {
        "title": "GATE CSE Subject-wise Practice",
        "description": "Explore questions and discussions across Algorithms, Data Structures, DBMS, OS, CN, COA and TOC.",
        "category": "Subject-wise Preparation",
        "type": "PRACTICE",
        "url": "https://gateoverflow.in/",
        "provider": "GateOverflow",
        "level": "INTERMEDIATE",
        "access": "FREE",
        "recommended": True,
        "featured": False,
    },
    {
        "title": "NPTEL Computer Science Courses",
        "description": "Explore university-level courses in computer science, mathematics, algorithms and related subjects.",
        "category": "Courses and Learning",
        "type": "COURSE",
        "url": "https://nptel.ac.in/courses",
        "provider": "NPTEL",
        "level": "ALL",
        "access": "FREEMIUM",
        "recommended": True,
        "featured": False,
    },
]

# ==========================================
# SAVE DATA TO DATABASE
# ==========================================

with transaction.atomic():

    category_objects = {}

    for item in categories_data:

        category, created = ResourceCategory.objects.get_or_create(
            hub=HUB,
            name=item["name"],
            defaults={
                "description": item["description"],
                "sort_order": item["order"],
                "is_active": True,
            }
        )

        category.description = item["description"]
        category.sort_order = item["order"]
        category.is_active = True
        category.save()

        category_objects[item["name"]] = category

        print(
            "Category created:" if created else "Category exists:",
            category.name
        )

    for index, item in enumerate(resources_data, start=1):

        category = category_objects[item["category"]]

        resource, created = Resource.objects.update_or_create(
            hub=HUB,
            title=item["title"],
            defaults={
                "category": category,
                "description": item["description"],
                "resource_type": item["type"],
                "url": item["url"],
                "provider": item["provider"],
                "level": item["level"],
                "access": item["access"],
                "is_recommended": item["recommended"],
                "is_featured": item["featured"],
                "is_published": True,
                "sort_order": index,
            }
        )

        print(
            "Resource created:" if created else "Resource updated:",
            resource.title
        )

print("\n========== GATE GHAZANA RESULT ==========")
print("Categories:", ResourceCategory.objects.filter(hub=HUB).count())
print("Total resources:", Resource.objects.filter(hub=HUB).count())
print(
    "Published resources:",
    Resource.objects.filter(hub=HUB, is_published=True).count()
)
print("=========================================")
