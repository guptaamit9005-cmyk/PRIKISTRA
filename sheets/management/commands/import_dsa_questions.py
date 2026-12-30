import csv

from django.core.management.base import BaseCommand, CommandError
from sheets.models import Category, Question, Sheet


class Command(BaseCommand):
    help = "Import DSA questions from CSV"

    def add_arguments(self, parser):
        parser.add_argument("csv_file", type=str)

    def handle(self, *args, **options):
        csv_file = options["csv_file"]

        try:
            sheet = Sheet.objects.get(
                slug="prikistra-complete-dsa-sheet"
            )
        except Sheet.DoesNotExist:
            raise CommandError(
                "Run setup_complete_dsa first."
            )

        created_count = 0
        updated_count = 0

        try:
            with open(
                csv_file,
                "r",
                encoding="utf-8-sig",
                newline=""
            ) as file:

                reader = csv.DictReader(file)

                required = {
                    "title",
                    "category",
                    "difficulty",
                    "platform",
                    "external_url"
                }

                if not required.issubset(set(reader.fieldnames or [])):
                    raise CommandError(
                        "CSV columns: title, category, difficulty, "
                        "platform, external_url"
                    )

                for row in reader:
                    title = row["title"].strip()
                    category_name = row["category"].strip()
                    difficulty = row["difficulty"].strip().title()
                    platform = row["platform"].strip()
                    external_url = row["external_url"].strip()

                    if not all([title, category_name, external_url]):
                        continue

                    if difficulty not in ["Easy", "Medium", "Hard"]:
                        raise CommandError(
                            f"Invalid difficulty: {difficulty}"
                        )

                    platforms = [
                        "LeetCode",
                        "GeeksforGeeks",
                        "CodeStudio",
                        "HackerRank",
                        "Other"
                    ]

                    if platform not in platforms:
                        platform = "Other"

                    try:
                        category = Category.objects.get(
                            name__iexact=category_name
                        )
                    except Category.DoesNotExist:
                        raise CommandError(
                            f"Category not found: {category_name}"
                        )

                    sheet.categories.add(category)

                    question, created = Question.objects.update_or_create(
                        sheet=sheet,
                        title=title,
                        defaults={
                            "category": category,
                            "difficulty": difficulty,
                            "platform": platform,
                            "external_url": external_url,
                            "description": row.get("description", "").strip(),
                            "order": int(row.get("order") or 0),
                            "is_active": True
                        }
                    )

                    if created:
                        created_count += 1
                    else:
                        updated_count += 1

        except FileNotFoundError:
            raise CommandError(f"CSV file not found: {csv_file}")

        self.stdout.write(
            self.style.SUCCESS(
                f"Import completed! Created: {created_count}, "
                f"Updated: {updated_count}"
            )
        )
