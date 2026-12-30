from django.core.management.base import BaseCommand, CommandError
from django.db import transaction
from django.utils.text import slugify

from sheets.models import Category, Sheet, Question


SHEET_TITLE = "Prikistra 100-Day Python Challenge"
SHEET_SLUG = "prikistra-100-day-python-challenge"

# Each row: (topic, daily task, difficulty, platform, reference_url)
EXERCISES_URL = "https://exercism.org/tracks/python/exercises"
PYTHON_TUTORIAL_URL = "https://docs.python.org/3/tutorial/"

QUESTIONS = [
    # DAYS 1-10: PYTHON FUNDAMENTALS
    ("Python Fundamentals", "Day 001 - Install Python, set up VS Code and print Hello World", "Easy", "Prikistra", PYTHON_TUTORIAL_URL),
    ("Python Fundamentals", "Day 002 - Build a program that displays your name, age and college", "Easy", "Prikistra", EXERCISES_URL),
    ("Python Fundamentals", "Day 003 - Create a calculator using input, int and float", "Easy", "Prikistra", EXERCISES_URL),
    ("Python Fundamentals", "Day 004 - Convert Celsius to Fahrenheit and Fahrenheit to Celsius", "Easy", "Prikistra", EXERCISES_URL),
    ("Python Fundamentals", "Day 005 - Calculate simple interest and compound interest", "Easy", "Prikistra", EXERCISES_URL),
    ("Python Fundamentals", "Day 006 - Swap two variables with and without a temporary variable", "Easy", "Prikistra", EXERCISES_URL),
    ("Python Fundamentals", "Day 007 - Calculate the area and perimeter of common shapes", "Easy", "Prikistra", EXERCISES_URL),
    ("Python Fundamentals", "Day 008 - Convert seconds into hours, minutes and seconds", "Easy", "Prikistra", EXERCISES_URL),
    ("Python Fundamentals", "Day 009 - Build a BMI calculator with formatted output", "Easy", "Prikistra", EXERCISES_URL),
    ("Python Fundamentals", "Day 010 - Create a bill generator with tax and discount", "Easy", "Prikistra", EXERCISES_URL),

    # DAYS 11-20: CONDITIONS AND LOOPS
    ("Conditions and Loops", "Day 011 - Check whether a number is positive, negative or zero", "Easy", "Prikistra", EXERCISES_URL),
    ("Conditions and Loops", "Day 012 - Check whether a number is even or odd", "Easy", "Prikistra", EXERCISES_URL),
    ("Conditions and Loops", "Day 013 - Find the largest of three numbers", "Easy", "Prikistra", EXERCISES_URL),
    ("Conditions and Loops", "Day 014 - Build a leap-year checker", "Easy", "Exercism", EXERCISES_URL),
    ("Conditions and Loops", "Day 015 - Print a multiplication table for any number", "Easy", "Prikistra", EXERCISES_URL),
    ("Conditions and Loops", "Day 016 - Find the factorial of a number using a loop", "Easy", "Prikistra", EXERCISES_URL),
    ("Conditions and Loops", "Day 017 - Generate the Fibonacci series up to n terms", "Easy", "Prikistra", EXERCISES_URL),
    ("Conditions and Loops", "Day 018 - Check whether a number is prime", "Easy", "Prikistra", EXERCISES_URL),
    ("Conditions and Loops", "Day 019 - Print all prime numbers in a given range", "Medium", "Prikistra", EXERCISES_URL),
    ("Conditions and Loops", "Day 020 - Build a number guessing game with limited attempts", "Easy", "Prikistra", EXERCISES_URL),

    # DAYS 21-30: STRINGS
    ("Strings", "Day 021 - Reverse a string without using slicing", "Easy", "Exercism", EXERCISES_URL),
    ("Strings", "Day 022 - Check whether a string is a palindrome", "Easy", "Exercism", EXERCISES_URL),
    ("Strings", "Day 023 - Count vowels, consonants, digits and spaces", "Easy", "Prikistra", EXERCISES_URL),
    ("Strings", "Day 024 - Count the frequency of every character in a string", "Easy", "Exercism", EXERCISES_URL),
    ("Strings", "Day 025 - Find the first non-repeating character", "Medium", "Exercism", EXERCISES_URL),
    ("Strings", "Day 026 - Check whether two strings are anagrams", "Easy", "Exercism", EXERCISES_URL),
    ("Strings", "Day 027 - Remove duplicate characters while preserving order", "Medium", "Prikistra", EXERCISES_URL),
    ("Strings", "Day 028 - Convert a sentence into title case without title()", "Easy", "Prikistra", EXERCISES_URL),
    ("Strings", "Day 029 - Build a word counter for a paragraph", "Easy", "Prikistra", EXERCISES_URL),
    ("Strings", "Day 030 - Implement a basic password strength checker", "Medium", "Prikistra", EXERCISES_URL),

    # DAYS 31-40: LISTS AND TUPLES
    ("Lists and Tuples", "Day 031 - Find the largest and smallest element in a list", "Easy", "Exercism", EXERCISES_URL),
    ("Lists and Tuples", "Day 032 - Calculate the sum and average of list elements", "Easy", "Prikistra", EXERCISES_URL),
    ("Lists and Tuples", "Day 033 - Remove duplicates from a list", "Easy", "Prikistra", EXERCISES_URL),
    ("Lists and Tuples", "Day 034 - Find the second-largest unique number in a list", "Medium", "Prikistra", EXERCISES_URL),
    ("Lists and Tuples", "Day 035 - Rotate a list to the right by k positions", "Medium", "Prikistra", EXERCISES_URL),
    ("Lists and Tuples", "Day 036 - Merge two sorted lists into one sorted list", "Medium", "Exercism", EXERCISES_URL),
    ("Lists and Tuples", "Day 037 - Flatten a nested list by one level", "Medium", "Prikistra", EXERCISES_URL),
    ("Lists and Tuples", "Day 038 - Split a list into chunks of a given size", "Medium", "Prikistra", EXERCISES_URL),
    ("Lists and Tuples", "Day 039 - Find common and uncommon elements in two lists", "Medium", "Prikistra", EXERCISES_URL),
    ("Lists and Tuples", "Day 040 - Create a student marks manager using lists and tuples", "Medium", "Prikistra", EXERCISES_URL),

    # DAYS 41-48: DICTIONARIES AND SETS
    ("Dictionaries and Sets", "Day 041 - Create a phone book using a dictionary", "Easy", "Prikistra", EXERCISES_URL),
    ("Dictionaries and Sets", "Day 042 - Count word frequency using a dictionary", "Easy", "Exercism", EXERCISES_URL),
    ("Dictionaries and Sets", "Day 043 - Merge two dictionaries and resolve duplicate keys", "Easy", "Prikistra", EXERCISES_URL),
    ("Dictionaries and Sets", "Day 044 - Group a list of names by their starting letter", "Medium", "Prikistra", EXERCISES_URL),
    ("Dictionaries and Sets", "Day 045 - Find union, intersection and difference of sets", "Easy", "Prikistra", EXERCISES_URL),
    ("Dictionaries and Sets", "Day 046 - Build an inventory tracker with item quantities", "Medium", "Prikistra", EXERCISES_URL),
    ("Dictionaries and Sets", "Day 047 - Sort dictionary records by value", "Medium", "Prikistra", EXERCISES_URL),
    ("Dictionaries and Sets", "Day 048 - Build a contact book with add, search, update and delete", "Medium", "Prikistra", EXERCISES_URL),

    # DAYS 49-58: FUNCTIONS AND RECURSION
    ("Functions and Recursion", "Day 049 - Write reusable functions for a basic calculator", "Easy", "Prikistra", EXERCISES_URL),
    ("Functions and Recursion", "Day 050 - Find factorial using recursion", "Easy", "Exercism", EXERCISES_URL),
    ("Functions and Recursion", "Day 051 - Find the nth Fibonacci number using recursion", "Medium", "Prikistra", EXERCISES_URL),
    ("Functions and Recursion", "Day 052 - Create a function that accepts any number of arguments", "Medium", "Prikistra", EXERCISES_URL),
    ("Functions and Recursion", "Day 053 - Use lambda, map and filter on a list of numbers", "Medium", "Prikistra", EXERCISES_URL),
    ("Functions and Recursion", "Day 054 - Build a function to validate email-like input", "Medium", "Prikistra", EXERCISES_URL),
    ("Functions and Recursion", "Day 055 - Implement binary search using recursion", "Medium", "Prikistra", EXERCISES_URL),
    ("Functions and Recursion", "Day 056 - Generate all permutations of a short string", "Hard", "Prikistra", EXERCISES_URL),
    ("Functions and Recursion", "Day 057 - Build a decorator that measures function execution time", "Hard", "Prikistra", PYTHON_TUTORIAL_URL),
    ("Functions and Recursion", "Day 058 - Create a generator for an infinite Fibonacci sequence", "Medium", "Prikistra", PYTHON_TUTORIAL_URL),

    # DAYS 59-68: OBJECT-ORIENTED PROGRAMMING
    ("Object-Oriented Programming", "Day 059 - Create a Student class with name, roll number and marks", "Easy", "Prikistra", PYTHON_TUTORIAL_URL),
    ("Object-Oriented Programming", "Day 060 - Create a BankAccount class with deposit and withdraw methods", "Easy", "Prikistra", PYTHON_TUTORIAL_URL),
    ("Object-Oriented Programming", "Day 061 - Demonstrate inheritance with Person and Student classes", "Easy", "Prikistra", PYTHON_TUTORIAL_URL),
    ("Object-Oriented Programming", "Day 062 - Demonstrate method overriding with a Shape hierarchy", "Medium", "Prikistra", PYTHON_TUTORIAL_URL),
    ("Object-Oriented Programming", "Day 063 - Implement encapsulation in an Employee class", "Medium", "Prikistra", PYTHON_TUTORIAL_URL),
    ("Object-Oriented Programming", "Day 064 - Build a Library and Book management system", "Medium", "Prikistra", PYTHON_TUTORIAL_URL),
    ("Object-Oriented Programming", "Day 065 - Implement class methods, static methods and properties", "Medium", "Prikistra", PYTHON_TUTORIAL_URL),
    ("Object-Oriented Programming", "Day 066 - Create a Vector class with operator overloading", "Hard", "Prikistra", PYTHON_TUTORIAL_URL),
    ("Object-Oriented Programming", "Day 067 - Use dataclasses to model a shopping cart", "Medium", "Prikistra", PYTHON_TUTORIAL_URL),
    ("Object-Oriented Programming", "Day 068 - Design a Parking Lot using object-oriented principles", "Hard", "Prikistra", PYTHON_TUTORIAL_URL),

    # DAYS 69-76: EXCEPTIONS AND FILE HANDLING
    ("Files and Exception Handling", "Day 069 - Handle invalid numeric input using try and except", "Easy", "Prikistra", "https://docs.python.org/3/tutorial/errors.html"),
    ("Files and Exception Handling", "Day 070 - Create and read a text file", "Easy", "Prikistra", "https://docs.python.org/3/tutorial/inputoutput.html"),
    ("Files and Exception Handling", "Day 071 - Count lines, words and characters in a text file", "Easy", "Prikistra", "https://docs.python.org/3/tutorial/inputoutput.html"),
    ("Files and Exception Handling", "Day 072 - Copy a file and handle missing-file errors", "Medium", "Prikistra", "https://docs.python.org/3/tutorial/errors.html"),
    ("Files and Exception Handling", "Day 073 - Read and write structured data using JSON", "Medium", "Prikistra", "https://docs.python.org/3/library/json.html"),
    ("Files and Exception Handling", "Day 074 - Read a CSV file and calculate column totals", "Medium", "Prikistra", "https://docs.python.org/3/library/csv.html"),
    ("Files and Exception Handling", "Day 075 - Create a custom exception for invalid transactions", "Medium", "Prikistra", "https://docs.python.org/3/tutorial/errors.html"),
    ("Files and Exception Handling", "Day 076 - Build a command-line notes app with file persistence", "Medium", "Prikistra", "https://docs.python.org/3/tutorial/inputoutput.html"),

    # DAYS 77-83: MODULES AND STANDARD LIBRARY
    ("Modules and Standard Library", "Day 077 - Split a program into reusable modules and import them", "Easy", "Prikistra", "https://docs.python.org/3/tutorial/modules.html"),
    ("Modules and Standard Library", "Day 078 - Generate secure random passwords using secrets", "Medium", "Prikistra", "https://docs.python.org/3/library/secrets.html"),
    ("Modules and Standard Library", "Day 079 - Build a date calculator using datetime", "Easy", "Prikistra", "https://docs.python.org/3/library/datetime.html"),
    ("Modules and Standard Library", "Day 080 - Create a countdown timer using time", "Easy", "Prikistra", "https://docs.python.org/3/library/time.html"),
    ("Modules and Standard Library", "Day 081 - Organise files into folders using pathlib", "Medium", "Prikistra", "https://docs.python.org/3/library/pathlib.html"),
    ("Modules and Standard Library", "Day 082 - Build a log file analyser using the logging module", "Medium", "Prikistra", "https://docs.python.org/3/library/logging.html"),
    ("Modules and Standard Library", "Day 083 - Create a virtual environment and install a package", "Easy", "Prikistra", "https://docs.python.org/3/tutorial/venv.html"),

    # DAYS 84-90: PYTHONIC PROGRAMMING AND ALGORITHMS
    ("Pythonic Programming and Algorithms", "Day 084 - Rewrite loops using list comprehensions", "Easy", "Prikistra", PYTHON_TUTORIAL_URL),
    ("Pythonic Programming and Algorithms", "Day 085 - Use dictionary and set comprehensions on sample data", "Medium", "Prikistra", PYTHON_TUTORIAL_URL),
    ("Pythonic Programming and Algorithms", "Day 086 - Implement an iterator for a custom collection", "Medium", "Prikistra", PYTHON_TUTORIAL_URL),
    ("Pythonic Programming and Algorithms", "Day 087 - Implement bubble sort and analyse its time complexity", "Easy", "Prikistra", EXERCISES_URL),
    ("Pythonic Programming and Algorithms", "Day 088 - Implement merge sort", "Medium", "Prikistra", EXERCISES_URL),
    ("Pythonic Programming and Algorithms", "Day 089 - Implement a stack and queue using classes", "Medium", "Prikistra", EXERCISES_URL),
    ("Pythonic Programming and Algorithms", "Day 090 - Solve the Two Sum problem using a dictionary", "Medium", "Exercism", EXERCISES_URL),

    # DAYS 91-100: PRACTICAL PROJECTS
    ("Python Projects", "Day 091 - Build a command-line To-Do application", "Medium", "Prikistra", PYTHON_TUTORIAL_URL),
    ("Python Projects", "Day 092 - Build an expense tracker that saves data to CSV", "Medium", "Prikistra", "https://docs.python.org/3/library/csv.html"),
    ("Python Projects", "Day 093 - Build a quiz application with score tracking", "Medium", "Prikistra", EXERCISES_URL),
    ("Python Projects", "Day 094 - Build a weather app using a public API", "Hard", "Prikistra", "https://docs.python.org/3/library/urllib.request.html"),
    ("Python Projects", "Day 095 - Build a web scraper with requests and Beautiful Soup", "Hard", "Prikistra", "https://www.crummy.com/software/BeautifulSoup/bs4/doc/"),
    ("Python Projects", "Day 096 - Analyse a CSV dataset using Pandas", "Medium", "Prikistra", "https://pandas.pydata.org/docs/getting_started/intro_tutorials/"),
    ("Python Projects", "Day 097 - Create data visualisations using Matplotlib", "Medium", "Prikistra", "https://matplotlib.org/stable/tutorials/index.html"),
    ("Python Projects", "Day 098 - Build a REST API endpoint using Django", "Hard", "Prikistra", "https://docs.djangoproject.com/en/stable/intro/tutorial01/"),
    ("Python Projects", "Day 099 - Build a mini Flask application with two routes", "Hard", "Prikistra", "https://flask.palletsprojects.com/en/stable/tutorial/"),
    ("Python Projects", "Day 100 - Build and document a complete Python portfolio project", "Hard", "Prikistra", PYTHON_TUTORIAL_URL),
]


class Command(BaseCommand):
    help = "Create the Prikistra 100-Day Python Challenge sheet."

    def field_names(self, model):
        return {field.name for field in model._meta.get_fields()}

    def check_required_fields(self, model, values, label):
        missing = []

        for field in model._meta.fields:
            if field.primary_key or field.auto_created:
                continue

            if getattr(field, "generated", False):
                continue

            if field.name in values or field.null or field.blank or field.has_default():
                continue

            if getattr(field, "auto_now", False) or getattr(field, "auto_now_add", False):
                continue

            missing.append(field.name)

        if missing:
            raise CommandError(
                f"Your {label} model has additional required fields: "
                f"{', '.join(missing)}. Check sheets/models.py before running this command."
            )

    def make_category(self, topic):
        category = Category.objects.filter(name__iexact=topic).first()

        if category:
            return category

        fields = self.field_names(Category)
        values = {"name": topic}

        if "slug" in fields:
            base_slug = slugify(topic) or "python-topic"
            candidate = base_slug
            suffix = 2

            while Category.objects.filter(slug=candidate).exists():
                candidate = f"{base_slug}-{suffix}"
                suffix += 1

            values["slug"] = candidate

        if "description" in fields:
            values["description"] = f"Daily Python practice: {topic}."

        self.check_required_fields(Category, values, "Category")

        return Category.objects.create(**values)

    @transaction.atomic
    def handle(self, *args, **options):
        if len(QUESTIONS) != 100:
            raise CommandError(
                f"Expected 100 daily tasks, found {len(QUESTIONS)}."
            )

        topic_names = list(dict.fromkeys(row[0] for row in QUESTIONS))

        categories = {
            topic: self.make_category(topic)
            for topic in topic_names
        }

        sheet_fields = self.field_names(Sheet)

        sheet_values = {
            "title": SHEET_TITLE,
            "slug": SHEET_SLUG,
            "description": (
                "A structured 100-day Python learning and practice challenge. "
                "Start with fundamentals, then practise problem solving, OOP, "
                "file handling, standard libraries, algorithms and practical projects."
            ),
            "track": "CORE_CS",
            "section": "TOPIC",
            "sort_order": 60,
            "is_published": True,
        }

        sheet_values = {
            key: value
            for key, value in sheet_values.items()
            if key in sheet_fields
        }

        self.check_required_fields(Sheet, sheet_values, "Sheet")

        sheet = Sheet.objects.filter(slug=SHEET_SLUG).first()

        if sheet is None:
            sheet = Sheet.objects.create(**sheet_values)
        else:
            for key, value in sheet_values.items():
                setattr(sheet, key, value)

            sheet.save()

        if "categories" not in sheet_fields:
            raise CommandError(
                "Sheet model is missing the expected categories relation."
            )

        sheet.categories.set(categories.values())

        question_fields = self.field_names(Question)

        created = 0
        updated = 0

        for day, (topic, title, difficulty, platform, url) in enumerate(
            QUESTIONS, start=1
        ):
            values = {
                "sheet": sheet,
                "category": categories[topic],
                "title": title,
                "difficulty": difficulty,
                "platform": platform,
                "external_url": url,
                "order": day,
                "is_active": True,
            }

            values = {
                key: value
                for key, value in values.items()
                if key in question_fields
            }

            self.check_required_fields(Question, values, "Question")

            question = Question.objects.filter(
                sheet=sheet,
                order=day
            ).first()

            if question is None:
                Question.objects.create(**values)
                created += 1
            else:
                for key, value in values.items():
                    setattr(question, key, value)

                question.save()
                updated += 1

        total = Question.objects.filter(
            sheet=sheet,
            is_active=True
        ).count()

        self.stdout.write(
            self.style.SUCCESS("100-Day Python Challenge is ready.")
        )

        self.stdout.write(f"Sheet: {sheet.title}")
        self.stdout.write(f"Slug: {sheet.slug}")
        self.stdout.write(f"Topics: {len(topic_names)}")
        self.stdout.write(f"New tasks: {created}")
        self.stdout.write(f"Updated tasks: {updated}")
        self.stdout.write(f"Active tasks in sheet: {total}")

        self.stdout.write(
            "Open: /sheets/prikistra-100-day-python-challenge/"
        )