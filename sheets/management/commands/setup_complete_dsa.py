from django.core.management.base import BaseCommand
from django.utils.text import slugify
from sheets.models import Category, Sheet


SECTIONS = [
    ("Beginner Problems", 83),
    ("Sorting", 7),
    ("Arrays", 32),
    ("Hashing", 6),
    ("Binary Search", 32),
    ("Strings (Basic and Medium)", 7),
    ("Recursion", 22),
    ("Linked-List", 49),
    ("Bit Manipulation", 14),
    ("Greedy Algorithms", 14),
    ("Sliding Window / 2 Pointer", 13),
    ("Stack / Queues", 31),
    ("Binary Trees", 32),
    ("Binary Search Trees", 15),
    ("Heaps", 20),
    ("Graphs", 46),
    ("Dynamic Programming", 53),
    ("Tries", 7),
    ("Strings (Advanced Algo)", 9),
    ("Maths", 3),
]


class Command(BaseCommand):
    help = "Setup Prikistra Complete DSA Sheet"

    def handle(self, *args, **options):

        sheet, created = Sheet.objects.get_or_create(
            slug="prikistra-complete-dsa-sheet",
            defaults={
                "title": "Prikistra Complete DSA Sheet",
                "description": (
                    "Complete Data Structures and Algorithms "
                    "learning path from beginner to advanced."
                ),
                "is_published": True,
            }
        )

        for name, count in SECTIONS:

            category, created = Category.objects.get_or_create(
                slug=slugify(name),
                defaults={
                    "name": name,
                    "description": f"Reference section with {count} items."
                }
            )

            sheet.categories.add(category)

            self.stdout.write(
                self.style.SUCCESS(f"Created/checked: {name}")
            )

        self.stdout.write(
            self.style.SUCCESS(
                "Prikistra Complete DSA Sheet setup completed!"
            )
        )