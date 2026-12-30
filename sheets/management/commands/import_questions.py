
import csv
from pathlib import Path

from django.core.management.base import BaseCommand, CommandError
from django.db import transaction

from sheets.models import Sheet, Category, Question


class Command(BaseCommand):
    help = "Import questions from a CSV file into a DSA sheet"

    def add_arguments(self, parser):
        parser.add_argument("--file", required=True, help="CSV file path")
        parser.add_argument("--sheet", required=True, help="Sheet slug")

    @transaction.atomic
    def handle(self, *args, **options):
        file_path = Path(options["file"])
        sheet_slug = options["sheet"]

        if not file_path.exists():
            raise CommandError(f"CSV file not found: {file_path}")

        try:
            sheet = Sheet.objects.get(slug=sheet_slug)
        except Sheet.DoesNotExist:
            raise CommandError(
                f"Sheet with slug '{sheet_slug}' not found."
            )

        required_columns = {
            "category",
            "title",
            "difficulty",
            "platform",
            "external_url",
            "order",
        }

        created_count = 0
        updated_count = 0
        skipped_count = 0

        valid_difficulties = {
            choice[0] for choice in Question.DIFFICULTY_CHOICES
        }
        valid_platforms = {
            choice[0] for choice in Question.PLATFORM_CHOICES
        }

        try:
            with file_path.open(
                "r", encoding="utf-8-sig", newline=""
            ) as csv_file:

                reader = csv.DictReader(csv_file)

                if not reader.fieldnames:
                    raise CommandError("CSV file is empty.")

                # Remove BOM and extra spaces from column names
                reader.fieldnames = [
                    name.strip().lstrip("\ufeff")
                    for name in reader.fieldnames
                ]

                missing = required_columns - set(reader.fieldnames)

                if missing:
                    raise CommandError(
                        "CSV must contain: "
                        + ", ".join(sorted(required_columns))
                        + f". Missing columns: {', '.join(sorted(missing))}"
                    )

                for row_number, row in enumerate(reader, start=2):
                    row = {
                        key.strip(): (value or "").strip()
                        for key, value in row.items()
                        if key is not None
                    }

                    if not row.get("title"):
                        skipped_count += 1
                        self.stdout.write(
                            self.style.WARNING(
                                f"Row {row_number}: Empty title skipped."
                            )
                        )
                        continue

                    category_name = row["category"]
                    title = row["title"]
                    difficulty = row["difficulty"].title()
                    platform = row["platform"]
                    external_url = row["external_url"]

                    try:
                        order = int(row["order"])
                    except (ValueError, TypeError):
                        raise CommandError(
                            f"Invalid order at row {row_number}."
                        )

                    if difficulty not in valid_difficulties:
                        raise CommandError(
                            f"Invalid difficulty '{difficulty}' "
                            f"at row {row_number}."
                        )

                    if platform not in valid_platforms:
                        raise CommandError(
                            f"Invalid platform '{platform}' "
                            f"at row {row_number}."
                        )

                    if not external_url.startswith(("http://", "https://")):
                        raise CommandError(
                            f"Invalid external URL at row {row_number}."
                        )

                    category = None

                    if category_name:
                        category, _ = Category.objects.get_or_create(
                            name=category_name
                        )

                    question, created = Question.objects.update_or_create(
                        sheet=sheet,
                        title=title,
                        defaults={
                            "category": category,
                            "difficulty": difficulty,
                            "platform": platform,
                            "external_url": external_url,
                            "order": order,
                            "is_active": True,
                        },
                    )

                    if created:
                        created_count += 1
                    else:
                        updated_count += 1

        except UnicodeDecodeError:
            raise CommandError(
                "Could not read CSV. Save it as UTF-8 CSV in VS Code."
            )

        self.stdout.write("")
        self.stdout.write(self.style.SUCCESS("Import complete!"))
        self.stdout.write(f"Created: {created_count}")
        self.stdout.write(f"Updated: {updated_count}")
        self.stdout.write(f"Skipped: {skipped_count}")
        self.stdout.write(
            f"Total questions in sheet: {sheet.questions.count()}"
        )
