
from django.db import transaction
from resource_hub.models import Resource, ResourceCategory

HUB = "ACADEMIC"

# =================================================
# 1. ACADEMIC GHAZANA CATEGORIES
# =================================================

categories_data = [
    {
        "name": "DBMS & SQL",
        "description": "Database management, SQL, normalization, transactions and practical queries.",
        "order": 1,
    },
    {
        "name": "Java & OOP",
        "description": "Core Java, object-oriented programming, inheritance, polymorphism and collections.",
        "order": 2,
    },
    {
        "name": "Computer Organization & Architecture",
        "description": "Computer architecture, CPU, memory, instructions, registers and I/O.",
        "order": 3,
    },
    {
        "name": "Design & Analysis of Algorithms",
        "description": "Algorithm design, complexity analysis, greedy methods, dynamic programming and graph algorithms.",
        "order": 4,
    },
    {
        "name": "Technical Communication",
        "description": "Technical writing, reports, presentations, interviews and professional communication.",
        "order": 5,
    },
    {
        "name": "KMCLU Official Syllabus",
        "description": "Official university syllabus and semester-wise academic documents.",
        "order": 6,
    },
]

# =================================================
# 2. ACADEMIC RESOURCES
# =================================================

resources_data = [

    # ---------------------------------------------
    # DBMS AND SQL
    # ---------------------------------------------

    {
        "title": "DBMS Complete Playlist - Gate Smashers",
        "description": "Complete DBMS video series covering database concepts, ER models, relational algebra, SQL, normalization and transactions.",
        "category": "DBMS & SQL",
        "type": "YOUTUBE",
        "url": "https://www.youtube.com/playlist?list=PLxCzCOWd7aiFAN6I8CuViBuCdJgiOkT2Y",
        "provider": "Gate Smashers",
        "level": "BEGINNER",
        "access": "FREE",
        "recommended": True,
        "featured": True,
    },

    {
        "title": "DBMS Complete Playlist - Jenny's Lectures",
        "description": "Detailed DBMS lectures for computer science students, including database design, SQL and normalization.",
        "category": "DBMS & SQL",
        "type": "YOUTUBE",
        "url": "https://www.youtube.com/playlist?list=PLdo5W4Nhv31b33kF46f9aFjoJPOkdlsRc",
        "provider": "Jenny's Lectures CS IT",
        "level": "BEGINNER",
        "access": "FREE",
        "recommended": True,
        "featured": False,
    },

    {
        "title": "DBMS - Neso Academy",
        "description": "Structured DBMS course covering relational databases, ER models, SQL and database concepts.",
        "category": "DBMS & SQL",
        "type": "WEBSITE",
        "url": "https://www.nesoacademy.org/cs/14-database-management-systems-dbms",
        "provider": "Neso Academy",
        "level": "INTERMEDIATE",
        "access": "FREEMIUM",
        "recommended": True,
        "featured": False,
    },

    {
        "title": "SQLBolt - Interactive SQL Practice",
        "description": "Practise SQL queries through interactive lessons and exercises.",
        "category": "DBMS & SQL",
        "type": "PRACTICE",
        "url": "https://sqlbolt.com/",
        "provider": "SQLBolt",
        "level": "BEGINNER",
        "access": "FREE",
        "recommended": True,
        "featured": False,
    },

    # ---------------------------------------------
    # JAVA AND OOP
    # ---------------------------------------------

    {
        "title": "Object Oriented Programming in Java",
        "description": "Java OOP course covering classes, objects, constructors, inheritance, polymorphism, interfaces and collections.",
        "category": "Java & OOP",
        "type": "YOUTUBE",
        "url": "https://www.youtube.com/playlist?list=PL9gnSGHSqcno1G3XjUbwzXHL8_EttOuKk",
        "provider": "Kunal Kushwaha",
        "level": "BEGINNER",
        "access": "FREE",
        "recommended": True,
        "featured": True,
    },

    {
        "title": "Java Programming Complete Playlist",
        "description": "Java fundamentals, programming concepts, classes, objects, inheritance and exception handling.",
        "category": "Java & OOP",
        "type": "YOUTUBE",
        "url": "https://www.youtube.com/playlist?list=PLBlnK6fEyqRjKA_NuK9mHmlk0dZzuP1P5",
        "provider": "Neso Academy",
        "level": "BEGINNER",
        "access": "FREE",
        "recommended": True,
        "featured": False,
    },

    {
        "title": "Java Tutorials for Beginners",
        "description": "Learn Java programming fundamentals and object-oriented programming through practical examples.",
        "category": "Java & OOP",
        "type": "YOUTUBE",
        "url": "https://www.youtube.com/playlist?list=PLu0W_9lII9agS67Uits0UnJyrYiXhDS6q",
        "provider": "CodeWithHarry",
        "level": "BEGINNER",
        "access": "FREE",
        "recommended": True,
        "featured": False,
    },

    {
        "title": "Java Programming - University of Helsinki",
        "description": "University-level Java programming course with structured learning and programming exercises.",
        "category": "Java & OOP",
        "type": "COURSE",
        "url": "https://java-programming.mooc.fi/",
        "provider": "University of Helsinki",
        "level": "INTERMEDIATE",
        "access": "FREE",
        "recommended": True,
        "featured": True,
    },

    # ---------------------------------------------
    # COMPUTER ORGANIZATION AND ARCHITECTURE
    # ---------------------------------------------

    {
        "title": "COA Complete Playlist - Gate Smashers",
        "description": "Computer Organization and Architecture lectures covering CPU, memory, addressing modes and instruction execution.",
        "category": "Computer Organization & Architecture",
        "type": "YOUTUBE",
        "url": "https://www.youtube.com/playlist?list=PLxCzCOWd7aiHMonh3G6QNKq53C6oNXGrX",
        "provider": "Gate Smashers",
        "level": "BEGINNER",
        "access": "FREE",
        "recommended": True,
        "featured": True,
    },

    {
        "title": "Computer Organization and Architecture - Neso Academy",
        "description": "Structured COA course covering memory hierarchy, number systems, machine instructions, ALU and control units.",
        "category": "Computer Organization & Architecture",
        "type": "WEBSITE",
        "url": "https://www.nesoacademy.org/cs/09-computer-organization-and-architecture",
        "provider": "Neso Academy",
        "level": "INTERMEDIATE",
        "access": "FREEMIUM",
        "recommended": True,
        "featured": False,
    },

    # ---------------------------------------------
    # DESIGN AND ANALYSIS OF ALGORITHMS
    # ---------------------------------------------

    {
        "title": "DAA Complete Playlist - Gate Smashers",
        "description": "Algorithm analysis, asymptotic notation, divide and conquer, greedy algorithms and dynamic programming.",
        "category": "Design & Analysis of Algorithms",
        "type": "YOUTUBE",
        "url": "https://www.youtube.com/playlist?list=PLxCzCOWd7aiHcmS4i14bI0VrMbZTUvlTa",
        "provider": "Gate Smashers",
        "level": "BEGINNER",
        "access": "FREE",
        "recommended": True,
        "featured": True,
    },

    {
        "title": "Design and Analysis of Algorithms - Neso Academy",
        "description": "Structured algorithm course covering complexity, searching, sorting and algorithm design techniques.",
        "category": "Design & Analysis of Algorithms",
        "type": "WEBSITE",
        "url": "https://www.nesoacademy.org/cs/16-design-and-analysis-of-algorithms",
        "provider": "Neso Academy",
        "level": "INTERMEDIATE",
        "access": "FREEMIUM",
        "recommended": True,
        "featured": False,
    },

    # ---------------------------------------------
    # TECHNICAL COMMUNICATION
    # ---------------------------------------------

    {
        "title": "Technical Communication for Engineers",
        "description": "IIT Roorkee course covering technical writing, abstracts, reports, research papers, charts, presentations and plagiarism.",
        "category": "Technical Communication",
        "type": "COURSE",
        "url": "https://nptel.ac.in/courses/121107451",
        "provider": "NPTEL - IIT Roorkee",
        "level": "BEGINNER",
        "access": "FREEMIUM",
        "recommended": True,
        "featured": True,
    },

    {
        "title": "Soft Skills - NPTEL",
        "description": "Communication skills, business writing, presentations, interviews, group discussions and professional skills.",
        "category": "Technical Communication",
        "type": "COURSE",
        "url": "https://nptel.ac.in/courses/109107121",
        "provider": "NPTEL - IIT Roorkee",
        "level": "BEGINNER",
        "access": "FREEMIUM",
        "recommended": True,
        "featured": False,
    },

    # ---------------------------------------------
    # OFFICIAL KMCLU SYLLABUS
    # ---------------------------------------------

    {
        "title": "KMCLU B.Tech CSE AI & ML - Second Year Official Syllabus",
        "description": "Official KMCLU syllabus PDF for B.Tech Computer Science and Engineering (Artificial Intelligence and Machine Learning), Second Year, covering Third and Fourth Semester.",
        "category": "KMCLU Official Syllabus",
        "type": "PDF",
        "url": "https://www.kmclu.ac.in/public/media/files/155117syllabus-cse-ai-ml-2nd-year.pdf",
        "provider": "KMCLU - Department of CSE",
        "level": "ALL",
        "access": "FREE",
        "recommended": True,
        "featured": True,
    },

    {
        "title": "KMCLU Official Syllabus Directory",
        "description": "Official university syllabus directory. Find B.Tech AI and ML, CSE and other programme syllabi.",
        "category": "KMCLU Official Syllabus",
        "type": "WEBSITE",
        "url": "https://www.kmclu.ac.in/pages/syllabus",
        "provider": "Khwaja Moinuddin Chishti Language University",
        "level": "ALL",
        "access": "FREE",
        "recommended": True,
        "featured": False,
    },

]

# =================================================
# 3. SAVE CATEGORIES AND RESOURCES
# =================================================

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
            "Category created:" if created else "Category updated:",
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

# =================================================
# 4. FINAL REPORT
# =================================================

print("\n========== ACADEMIC GHAZANA RESULT ==========")

print(
    "Categories:",
    ResourceCategory.objects.filter(hub=HUB).count()
)

print(
    "Total Academic Resources:",
    Resource.objects.filter(hub=HUB).count()
)

print(
    "Published Resources:",
    Resource.objects.filter(
        hub=HUB,
        is_published=True
    ).count()
)

print(
    "YouTube Playlists:",
    Resource.objects.filter(
        hub=HUB,
        resource_type="YOUTUBE",
        is_published=True
    ).count()
)

print(
    "KMCLU Syllabus Resources:",
    Resource.objects.filter(
        hub=HUB,
        category__name="KMCLU Official Syllabus",
        is_published=True
    ).count()
)

print("==============================================")
print("Academic Ghazana updated successfully!")
