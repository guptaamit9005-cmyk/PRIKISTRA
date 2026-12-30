from django.apps import apps
from django.core.management.base import BaseCommand, CommandError
from django.db import models, transaction
from django.utils.text import slugify


# Format:
# hub, category, title, description, provider, type, level, url, featured

RESOURCES = [
    # ========================= ACADEMIC GHAZANA =========================

    (
        "ACADEMIC", "C Programming", "C Programming — Complete Playlist",
        "C fundamentals, operators, loops, functions, recursion, arrays, pointers, strings, structures and file handling.",
        "Neso Academy", "YOUTUBE", "BEGINNER",
        "https://www.youtube.com/playlist?list=PLBlnK6fEyqRggZZgYpPMUxdY1CYkZtARR", True,
    ),
    (
        "ACADEMIC", "C Programming", "C Programming & Data Structures",
        "C programming fundamentals with stacks, queues, linked lists, trees, heaps and graphs.",
        "Neso Academy", "YOUTUBE", "BEGINNER",
        "https://www.youtube.com/playlist?list=PLBlnK6fEyqRhX6r2uhhlubuF5QextdCSM", True,
    ),
    (
        "ACADEMIC", "C Programming", "Programming in C",
        "University-style C programming lectures and problem-solving fundamentals.",
        "Jenny's Lectures CS/IT", "YOUTUBE", "BEGINNER",
        "https://www.youtube.com/playlist?list=PLdo5W4Nhv31a8UcMN9-35ghv8qyFWD9_S", False,
    ),
    (
        "ACADEMIC", "C Programming", "Programming, Data Structures and Algorithms using C",
        "IIT Madras NPTEL course combining C programming, data structures and algorithms. Audit learning is free; certification may require an exam fee.",
        "NPTEL — IIT Madras", "COURSE", "INTERMEDIATE",
        "https://nptel.ac.in/courses/106106127", True,
    ),
    (
        "ACADEMIC", "Data Structures and Algorithms", "Data Structures and Algorithms",
        "IIT Delhi NPTEL course for strengthening data structures and algorithm concepts.",
        "NPTEL — IIT Delhi", "COURSE", "INTERMEDIATE",
        "https://www.nptel.ac.in/courses/106102064", True,
    ),
    (
        "ACADEMIC", "Digital Electronics", "Digital Electronics — Complete Course",
        "Number systems, Boolean algebra, logic gates, minimisation, combinational and sequential logic.",
        "Neso Academy", "YOUTUBE", "BEGINNER",
        "https://www.youtube.com/playlist?list=PLBlnK6fEyqRh6isJ01MBnbNpV3ZsktSyS", True,
    ),
    (
        "ACADEMIC", "Digital Electronics", "Digital Electronics — NPTEL Course",
        "University-level digital electronics and digital circuit concepts.",
        "NPTEL — IIT Kharagpur", "COURSE", "INTERMEDIATE",
        "https://nptel.ac.in/courses/108105132", False,
    ),
    (
        "ACADEMIC", "Analog Electronics", "Analog Electronic Circuits",
        "Circuit fundamentals and analog electronic circuit design.",
        "NPTEL — IIT Madras", "COURSE", "INTERMEDIATE",
        "https://nptel.ac.in/courses/108106188", True,
    ),
    (
        "ACADEMIC", "Analog Electronics", "Analog Electronic Circuit",
        "Amplifier design, MOS devices, operational amplifiers and power amplifiers.",
        "NPTEL — IIT Delhi", "COURSE", "INTERMEDIATE",
        "https://nptel.ac.in/courses/108102112", False,
    ),
    (
        "ACADEMIC", "Basic Electrical Engineering", "Basic Electrical Circuits",
        "Voltage, current, RLC elements, Kirchhoff's laws, nodal and mesh analysis, circuit theorems and op-amps.",
        "NPTEL — IIT Madras", "COURSE", "BEGINNER",
        "https://www.nptel.ac.in/courses/117106108", True,
    ),
    (
        "ACADEMIC", "Engineering Chemistry", "Concepts of Chemistry for Engineering",
        "Core physical, inorganic and organic chemistry concepts for engineering students.",
        "NPTEL — IIT Bombay", "COURSE", "BEGINNER",
        "https://nptel.ac.in/courses/104101130", True,
    ),
    (
        "ACADEMIC", "Professional Communication", "Technical English for Engineers",
        "Grammar, reading, writing, listening, note-taking, summarising, report writing and vocabulary.",
        "NPTEL — IIT Madras", "COURSE", "BEGINNER",
        "https://nptel.ac.in/courses/109106094", True,
    ),
    (
        "ACADEMIC", "Professional Communication", "Enhancing Soft Skills and Personality",
        "Interpersonal communication, confidence, positive attitude and professional skills.",
        "NPTEL — IIT Kanpur", "COURSE", "BEGINNER",
        "https://nptel.ac.in/courses/109104115", True,
    ),
    (
        "ACADEMIC", "Engineering Mathematics", "Engineering Mathematics — I",
        "Calculus, linear algebra and differential equations for engineering students.",
        "NPTEL — IIT Kharagpur", "COURSE", "BEGINNER",
        "https://www.nptel.ac.in/courses/111105121", False,
    ),
    (
        "ACADEMIC", "Discrete Mathematics", "Discrete Mathematics",
        "Logic, sets, relations, partial orders, lattices, functions and counting.",
        "Neso Academy", "COURSE", "INTERMEDIATE",
        "https://www.nesoacademy.org/cs/07-discretemathematics", False,
    ),
    (
        "ACADEMIC", "DBMS and SQL", "Database Management Systems",
        "Relational databases, ER models, SQL, MySQL practicals and normalization.",
        "Neso Academy", "COURSE", "BEGINNER",
        "https://www.nesoacademy.org/cs/14-database-management-systems-dbms", True,
    ),
    (
        "ACADEMIC", "Operating Systems", "Operating System",
        "Processes, threads, CPU scheduling, synchronization, deadlocks, memory and file systems.",
        "Neso Academy", "COURSE", "INTERMEDIATE",
        "https://www.nesoacademy.org/cs/03-operating-system", False,
    ),
    (
        "ACADEMIC", "Computer Networks", "Computer Networks",
        "Data-link, network, transport and application layers, routing and subnetting.",
        "Neso Academy", "COURSE", "INTERMEDIATE",
        "https://www.nesoacademy.org/cs/06-computer-networks", False,
    ),
    (
        "ACADEMIC", "Computer Organization and Architecture", "Computer Organization and Architecture",
        "Number systems, memory hierarchy, machine instructions, ALU, datapath, control and pipelining.",
        "Neso Academy", "COURSE", "INTERMEDIATE",
        "https://www.nesoacademy.org/cs/09-computerorganization-and-architecture", False,
    ),
    (
        "ACADEMIC", "Theory of Computation", "Theory of Computation",
        "Finite automata, DFA/NFA, regular expressions, pumping lemma and related concepts.",
        "Neso Academy", "COURSE", "INTERMEDIATE",
        "https://www.nesoacademy.org/cs/04-theory-of-computation", False,
    ),
    (
        "ACADEMIC", "Environmental Science", "Environmental Science",
        "Undergraduate environmental studies and sustainability concepts.",
        "NPTEL — IIT Kharagpur", "COURSE", "BEGINNER",
        "https://www.nptel.ac.in/courses/109105203", False,
    ),
    (
        "ACADEMIC", "Web Development", "MDN Learn Web Development",
        "A documentation-based learning path for HTML, CSS, JavaScript and modern web development.",
        "MDN Web Docs", "WEBSITE", "BEGINNER",
        "https://developer.mozilla.org/en-US/docs/Learn_web_development", False,
    ),
    (
        "ACADEMIC", "Python and Data Science", "Python Micro-Courses",
        "Hands-on beginner Python lessons with practical exercises.",
        "Kaggle Learn", "COURSE", "BEGINNER",
        "https://www.kaggle.com/learn/python", False,
    ),
    (
        "ACADEMIC", "SQL and Databases", "SQLBolt — Interactive SQL Lessons",
        "Interactive lessons and exercises for practising SQL queries in the browser.",
        "SQLBolt", "WEBSITE", "BEGINNER",
        "https://sqlbolt.com/", False,
    ),
    (
        "ACADEMIC", "C++ and OOP", "Learn C++ — Complete Learning Website",
        "C++ fundamentals, object-oriented programming and modern language concepts.",
        "LearnCpp", "WEBSITE", "BEGINNER",
        "https://www.learncpp.com/", False,
    ),
    (
        "ACADEMIC", "Git and GitHub", "GitHub Skills",
        "Practical repository-based lessons for GitHub workflows and collaboration.",
        "GitHub", "WEBSITE", "BEGINNER",
        "https://skills.github.com/", False,
    ),

    # ============================ GATE GHAZANA ===========================

    (
        "GATE", "Programming and C", "C Programming — Neso Academy",
        "GATE-oriented C programming lectures covering pointers, arrays, functions, recursion and structures.",
        "Neso Academy", "YOUTUBE", "INTERMEDIATE",
        "https://www.youtube.com/playlist?list=PLxCzCOWd7aiGmiGlDOuRMJYG8tOVuapB", True,
    ),
    (
        "GATE", "Data Structures and Algorithms", "Data Structures — Gate Smashers",
        "Arrays, linked lists, stacks, queues, trees and graphs for GATE preparation.",
        "Gate Smashers", "YOUTUBE", "INTERMEDIATE",
        "https://www.youtube.com/playlist?list=PLxCzCOWd7aiEwaANNt3OqJPVIxwp2ebiT", True,
    ),
    (
        "GATE", "Algorithms", "Design and Analysis of Algorithms — Gate Smashers",
        "Time complexity, searching, sorting, graph algorithms and algorithm design strategies.",
        "Gate Smashers", "YOUTUBE", "INTERMEDIATE",
        "https://www.youtube.com/playlist?list=PLxCzCOWd7aiHcmS4i14bI0VrMbZTUvlTa", True,
    ),
    (
        "GATE", "Discrete Mathematics", "Discrete Mathematics — Gate Smashers",
        "Logic, sets, relations, combinatorics and discrete mathematics topics.",
        "Gate Smashers", "YOUTUBE", "INTERMEDIATE",
        "https://www.youtube.com/playlist?list=PLxCzCOWd7aiH2wwES9vPWsEL6ipTaUSl3", True,
    ),
    (
        "GATE", "Digital Logic", "Digital Logic — Gate Smashers",
        "Boolean algebra, logic gates, minimisation and digital circuits.",
        "Gate Smashers", "YOUTUBE", "INTERMEDIATE",
        "https://www.youtube.com/playlist?list=PLxCzCOWd7aiGmXg4NoX6R31AsC5LeCPHe", True,
    ),
    (
        "GATE", "Computer Organization and Architecture", "COA — Gate Smashers",
        "Computer organisation, memory, instructions and architecture fundamentals.",
        "Gate Smashers", "YOUTUBE", "INTERMEDIATE",
        "https://www.youtube.com/playlist?list=PLxCzCOWd7aiHMonh3G6QNKq53C6oNXGrX", True,
    ),
    (
        "GATE", "Operating Systems", "Operating Systems — Gate Smashers",
        "Processes, CPU scheduling, synchronization, deadlocks, memory and file systems.",
        "Gate Smashers", "YOUTUBE", "INTERMEDIATE",
        "https://www.youtube.com/playlist?list=PLxCzCOWd7aiGz9donHRrE9I3Mwn6XdP8p", True,
    ),
    (
        "GATE", "DBMS", "DBMS — Gate Smashers",
        "ER model, relational algebra, SQL, functional dependencies and normalization.",
        "Gate Smashers", "YOUTUBE", "INTERMEDIATE",
        "https://www.youtube.com/playlist?list=PLxCzCOWd7aiFAN6I8CuViBuCdJgiOkT2Y", True,
    ),
    (
        "GATE", "Computer Networks", "Computer Networks — Gate Smashers",
        "Networking layers, protocols, subnetting, routing and transport concepts.",
        "Gate Smashers", "YOUTUBE", "INTERMEDIATE",
        "https://www.youtube.com/playlist?list=PLxCzCOWd7aiGFBD2-2joCpWOLUrDLvVV_", True,
    ),
    (
        "GATE", "Theory of Computation", "Theory of Computation — Gate Smashers",
        "Automata, grammars, regular languages and computability.",
        "Gate Smashers", "YOUTUBE", "INTERMEDIATE",
        "https://www.gatesmashers.com/roadmaps/theory-of-computation", True,
    ),
    (
        "GATE", "Compiler Design", "Compiler Design — Gate Smashers",
        "Lexical analysis, parsing, syntax-directed translation and code generation.",
        "Gate Smashers", "YOUTUBE", "INTERMEDIATE",
        "https://www.youtube.com/playlist?list=PLxCzCOWd7aiEKtKSIHYusizkESC42diyc", True,
    ),
    (
        "GATE", "Previous Year Questions", "GATE Overflow — PYQs and Discussions",
        "Community question bank and discussions for GATE Computer Science previous-year questions.",
        "GATE Overflow", "WEBSITE", "INTERMEDIATE",
        "https://gateoverflow.in/", True,
    ),
    (
        "GATE", "Official Study Catalogue", "NPTEL Computer Science Course Catalogue",
        "Browse IIT/NPTEL computer-science courses in operating systems, algorithms, databases and architecture.",
        "NPTEL", "WEBSITE", "INTERMEDIATE",
        "https://nptel.ac.in/courses?disciplineID=111", False,
    ),
]


class Command(BaseCommand):
    help = "Add curated resources to Academic Ghazana and GATE Ghazana."

    def find_models(self):
        try:
            app_config = apps.get_app_config("resource_hub")
        except LookupError as exc:
            raise CommandError(
                "Django app 'resource_hub' was not found in INSTALLED_APPS. "
                "Check the app name in config/settings.py."
            ) from exc

        app_models = list(app_config.get_models())
        candidates = []

        for resource_model in app_models:
            names = {field.name for field in resource_model._meta.fields}
            has_title = "title" in names

            url_name = next(
                (
                    name for name in (
                        "url", "link", "resource_url", "external_url"
                    )
                    if name in names
                ),
                None,
            )

            if not has_title or not url_name:
                continue

            for field in resource_model._meta.fields:
                if not isinstance(
                    field, (models.ForeignKey, models.OneToOneField)
                ):
                    continue

                category_model = field.remote_field.model
                category_names = {
                    f.name for f in category_model._meta.fields
                }

                if "name" in category_names and "slug" in category_names:
                    candidates.append(
                        (resource_model, category_model, field.name, url_name)
                    )

        if not candidates:
            raise CommandError(
                "Could not identify the Resource and Category models in "
                "resource_hub. Expected a resource model with title + URL "
                "and a ForeignKey to a category model with name + slug. "
                "Check resource_hub/models.py."
            )

        candidates.sort(
            key=lambda row: (
                row[0].__name__.lower()
                not in {"resource", "ghazanaresource"},
                row[2] != "category",
                row[1].__name__.lower()
                not in {"resourcecategory", "category", "ghazanacategory"},
            )
        )

        return candidates[0]

    def selected_choice(self, field, preferred, default=None):
        choices = list(getattr(field, "choices", []) or [])

        if not choices:
            return default if default is not None else preferred

        flat = []

        for value, label in choices:
            if isinstance(label, (list, tuple)):
                for inner_value, inner_label in label:
                    flat.append((inner_value, str(inner_label)))
            else:
                flat.append((value, str(label)))

        tokens = {
            "YOUTUBE": ("youtube", "video", "playlist"),
            "COURSE": ("course", "mooc", "lecture"),
            "WEBSITE": ("website", "web", "link", "tool", "platform"),
            "PDF": ("pdf", "document", "notes", "study material"),
            "BEGINNER": ("beginner", "basic", "all levels", "all"),
            "INTERMEDIATE": ("intermediate", "medium", "all levels", "all"),
            "FREE": ("free", "audit", "open access"),
        }.get(preferred, (preferred.lower(),))

        for value, label in flat:
            haystack = f"{value} {label}".lower()

            if any(token in haystack for token in tokens):
                return value

        return flat[0][0]

    def scope_values(self, model, hub):
        """Find model fields that separate Academic and GATE resources."""
        values = {}

        for field in model._meta.fields:
            fname = field.name.lower()

            if fname in {
                "hub", "hub_type", "library", "library_type",
                "collection", "resource_hub",
            }:
                choices = list(getattr(field, "choices", []) or [])

                if choices:
                    wanted = "academic" if hub == "ACADEMIC" else "gate"
                    flat = []

                    for value, label in choices:
                        if isinstance(label, (list, tuple)):
                            flat.extend(
                                (iv, str(il)) for iv, il in label
                            )
                        else:
                            flat.append((value, str(label)))

                    match = next(
                        (
                            value for value, label in flat
                            if wanted in f"{value} {label}".lower()
                        ),
                        None,
                    )

                    if match is not None:
                        values[field.name] = match
                    else:
                        raise CommandError(
                            f"Cannot map {hub} to choices for "
                            f"{model.__name__}.{field.name}: {choices}"
                        )
                else:
                    values[field.name] = hub

            elif fname in {"is_gate", "gate_only"} and isinstance(
                field, models.BooleanField
            ):
                values[field.name] = hub == "GATE"

            elif fname in {"is_academic", "academic_only"} and isinstance(
                field, models.BooleanField
            ):
                values[field.name] = hub == "ACADEMIC"

        return values

    def set_bool_fields(self, model, values, names, value=True):
        field_names = {
            field.name for field in model._meta.fields
        }

        for name in names:
            if name in field_names:
                values[name] = value

    def set_slug(self, model, values, hub, category_name):
        field_names = {
            field.name for field in model._meta.fields
        }

        if "slug" not in field_names:
            return

        base = f"{hub.lower()}-{slugify(category_name)}"
        candidate = base
        index = 2

        manager = model._default_manager

        while manager.filter(slug=candidate).exists():
            candidate = f"{base}-{index}"
            index += 1

        values["slug"] = candidate

    def validate_required(self, model, values, label):
        missing = []

        for field in model._meta.fields:
            if (
                field.primary_key
                or field.auto_created
                or getattr(field, "generated", False)
            ):
                continue

            if (
                field.name in values
                or field.null
                or field.blank
                or field.has_default()
            ):
                continue

            if isinstance(
                field,
                (models.AutoField, models.BigAutoField, models.SmallAutoField),
            ):
                continue

            if field.auto_now or field.auto_now_add:
                continue

            missing.append(field.name)

        if missing:
            raise CommandError(
                f"The {label} model has additional required fields: "
                f"{', '.join(missing)}. Check resource_hub/models.py "
                "before running this command."
            )

    @transaction.atomic
    def handle(self, *args, **options):
        Resource, Category, category_fk, url_field = self.find_models()

        resource_field_names = {
            field.name for field in Resource._meta.fields
        }

        category_field_names = {
            field.name for field in Category._meta.fields
        }

        category_hub_supported = bool(
            self.scope_values(Category, "ACADEMIC")
            or self.scope_values(Category, "GATE")
        )

        resource_hub_supported = bool(
            self.scope_values(Resource, "ACADEMIC")
            or self.scope_values(Resource, "GATE")
        )

        if not category_hub_supported and not resource_hub_supported:
            raise CommandError(
                "No hub/library field found on Resource or Category. "
                "The existing view needs a way to separate Academic and "
                "GATE resources. Check resource_hub/models.py and views.py."
            )

        created_categories = 0
        created_resources = 0
        updated_resources = 0
        categories_cache = {}

        for (
            hub,
            category_name,
            title,
            description,
            provider,
            kind,
            level,
            url,
            featured,
        ) in RESOURCES:

            category_scope = self.scope_values(Category, hub)
            resource_scope = self.scope_values(Resource, hub)

            cache_key = (hub, category_name)

            if cache_key not in categories_cache:
                category_lookup = {"name__iexact": category_name}
                category_lookup.update(category_scope)

                category = Category._default_manager.filter(
                    **category_lookup
                ).first()

                if category is None:
                    category_values = {
                        "name": category_name
                    }

                    if "description" in category_field_names:
                        category_values["description"] = (
                            f"Curated learning resources for {category_name}."
                        )

                    category_values.update(category_scope)

                    self.set_bool_fields(
                        Category,
                        category_values,
                        ("is_active", "active", "is_published"),
                        True,
                    )

                    self.set_slug(
                        Category,
                        category_values,
                        hub,
                        category_name,
                    )

                    self.validate_required(
                        Category,
                        category_values,
                        "Category",
                    )

                    category = Category._default_manager.create(
                        **category_values
                    )

                    created_categories += 1

                categories_cache[cache_key] = category

            category = categories_cache[cache_key]

            values = {
                category_fk: category,
                url_field: url,
                "title": title,
            }

            for field_name, field_value in (
                ("description", description),
                ("provider", provider),
                ("source", provider),
                ("platform", provider),
            ):
                if field_name in resource_field_names:
                    values[field_name] = field_value

            for field_name, wanted in (
                ("resource_type", kind),
                ("type", kind),
                ("level", level),
                ("difficulty", level),
                ("access", "FREE"),
                ("access_type", "FREE"),
            ):
                if field_name in resource_field_names:
                    field = Resource._meta.get_field(field_name)
                    values[field_name] = self.selected_choice(
                        field, wanted, wanted
                    )

            values.update(resource_scope)

            self.set_bool_fields(
                Resource,
                values,
                ("is_active", "active", "is_published", "published"),
                True,
            )

            self.set_bool_fields(
                Resource,
                values,
                ("is_recommended",),
                True,
            )

            self.set_bool_fields(
                Resource,
                values,
                ("is_featured",),
                featured,
            )

            for field_name in ("sort_order", "order", "position"):
                if (
                    field_name in resource_field_names
                    and field_name not in values
                ):
                    values[field_name] = len(categories_cache) * 10 + 1
                    break

            if "slug" in resource_field_names:
                values["slug"] = slugify(
                    f"{hub}-{title}"
                )[:180]

            self.validate_required(
                Resource,
                values,
                "Resource",
            )

            resource_lookup = {
                url_field: url,
                category_fk: category,
            }

            resource_lookup.update(resource_scope)

            existing = Resource._default_manager.filter(
                **resource_lookup
            ).first()

            if existing is None:
                Resource._default_manager.create(**values)
                created_resources += 1
            else:
                for key, value in values.items():
                    setattr(existing, key, value)

                existing.save()
                updated_resources += 1

        self.stdout.write(
            self.style.SUCCESS(
                "Ghazana resources seed completed."
            )
        )

        self.stdout.write(f"Resource model: {Resource.__name__}")
        self.stdout.write(f"Category model: {Category.__name__}")
        self.stdout.write(f"New categories: {created_categories}")
        self.stdout.write(f"New resources: {created_resources}")
        self.stdout.write(f"Updated resources: {updated_resources}")
        self.stdout.write(f"Total curated links: {len(RESOURCES)}")

        self.stdout.write(
            "Open Academic Ghazana and GATE Ghazana to view resources."
        )
