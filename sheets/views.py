
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import (
    Count,
    Q,
    Case,
    When,
    Value,
    IntegerField,
)
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone

from .models import Category, Sheet, Question, QuestionProgress


# =====================================================
# STRIVER'S A2Z DSA TOPIC ORDER
# =====================================================

DSA_TOPIC_ORDER = [
    "Beginner Problems",
    "Sorting",
    "Arrays",
    "Hashing",
    "Binary Search",
    "Strings (Basic and Medium)",
    "Recursion",
    "Linked-List",
    "Bit Manipulation",
    "Greedy Algorithms",
    "Sliding Window / 2 Pointer",
    "Stack / Queues",
    "Binary Trees",
    "Binary Search Trees",
    "Heaps",
    "Graphs",
    "Dynamic Programming",
    "Tries",
    "Strings (Advanced Algo)",
    "Maths",
]


# =====================================================
# HELPER: CUSTOM TOPIC ORDERING
# =====================================================

def get_topic_ordering():

    return Case(
        *[
            When(
                category__name=name,
                then=Value(index)
            )
            for index, name in enumerate(DSA_TOPIC_ORDER)
        ],
        default=Value(999),
        output_field=IntegerField()
    )


# =====================================================
# HELPER: CATEGORY ORDERING
# =====================================================

def get_category_ordering():

    return Case(
        *[
            When(
                name=name,
                then=Value(index)
            )
            for index, name in enumerate(DSA_TOPIC_ORDER)
        ],
        default=Value(999),
        output_field=IntegerField()
    )


# =====================================================
# 1. PREP HUB - DSA, CORE CS, SYSTEM DESIGN
# =====================================================

@login_required
def sheet_list(request):

    track = request.GET.get("track", "DSA").upper()

    valid_tracks = ["DSA", "CORE_CS", "SYSTEM_DESIGN"]

    if track not in valid_tracks:
        track = "DSA"

    search_query = request.GET.get("q", "").strip()
    selected_category = request.GET.get("category", "").strip()

    all_sheets = Sheet.objects.filter(
        is_published=True,
        track=track
    )

    sheets = (
        all_sheets
        .annotate(
            question_count=Count(
                "questions",
                filter=Q(questions__is_active=True),
                distinct=True
            )
        )
        .prefetch_related("categories")
        .order_by("sort_order", "id")
    )

    # Search

    if search_query:
        sheets = sheets.filter(
            Q(title__icontains=search_query)
            | Q(description__icontains=search_query)
        )

    # Category filter

    if selected_category:
        sheets = sheets.filter(
            categories__slug=selected_category
        )

    # Available categories

    categories = (
        Category.objects
        .filter(
            sheets__track=track,
            sheets__is_published=True
        )
        .distinct()
        .order_by("name")
    )

    # Section labels

    section_labels = dict(Sheet.SECTION_CHOICES)

    section_order = [
        "START",
        "LEARN",
        "REVISE",
        "CONCEPTS",
        "TOPIC",
        "COMPANY",
        "FUNDAMENTALS",
        "ADVANCED",
        "LLD",
        "HLD",
        "CASE_STUDIES",
        "OTHER",
    ]

    # Group sheets by section

    sheet_sections = []

    for section_code in section_order:

        section_sheets = [
            sheet for sheet in sheets
            if sheet.section == section_code
        ]

        if section_sheets:
            sheet_sections.append({
                "code": section_code,
                "title": section_labels.get(
                    section_code,
                    "Other Resources"
                ),
                "sheets": section_sheets,
            })

    # Statistics

    total_sheets = all_sheets.count()

    total_questions = Question.objects.filter(
        is_active=True,
        sheet__is_published=True,
        sheet__track=track
    ).count()

    context = {
        "track": track,
        "sheets": sheets,
        "sheet_sections": sheet_sections,
        "categories": categories,
        "search_query": search_query,
        "selected_category": selected_category,
        "total_sheets": total_sheets,
        "total_questions": total_questions,
    }

    return render(
        request,
        "sheets/sheet_list.html",
        context
    )


# =====================================================
# 2. SHEET DETAIL - STRIVER'S CUSTOM TOPIC ORDER
# =====================================================

@login_required
def sheet_detail(request, slug):

    sheet = get_object_or_404(
        Sheet,
        slug=slug,
        is_published=True
    )

    # Fetch questions in Striver's topic sequence.
    # Questions in the same category stay together.
    # Admin's question order is preserved inside each topic.

    questions = (
        Question.objects
        .filter(
            sheet=sheet,
            is_active=True
        )
        .select_related("category")
        .annotate(
            topic_position=get_topic_ordering()
        )
        .order_by(
            "topic_position",
            "category_id",
            "order",
            "id"
        )
    )

    # User-specific progress

    progress_map = {
        item.question_id: item.is_solved
        for item in QuestionProgress.objects.filter(
            user=request.user,
            question__sheet=sheet
        )
    }

    question_data = []

    for question in questions:

        question_data.append({
            "question": question,
            "is_solved": progress_map.get(
                question.id,
                False
            )
        })

    # Overall progress

    total_questions = len(question_data)

    solved_count = sum(
        1 for item in question_data
        if item["is_solved"]
    )

    remaining_questions = total_questions - solved_count

    progress_percent = (
        round((solved_count / total_questions) * 100)
        if total_questions > 0 else 0
    )

    # Difficulty statistics

    difficulty_counts = {
        "Easy": 0,
        "Medium": 0,
        "Hard": 0,
    }

    for item in question_data:

        difficulty = item["question"].difficulty

        if difficulty in difficulty_counts:
            difficulty_counts[difficulty] += 1

    # Unique categories in this sheet, in custom order

    categories = (
        Category.objects
        .filter(
            questions__sheet=sheet,
            questions__is_active=True
        )
        .distinct()
        .annotate(
            topic_position=get_category_ordering()
        )
        .order_by(
            "topic_position",
            "name"
        )
    )

    context = {
        "sheet": sheet,
        "question_data": question_data,
        "categories": categories,
        "total_questions": total_questions,
        "solved_count": solved_count,
        "remaining_questions": remaining_questions,
        "progress_percent": progress_percent,
        "difficulty_counts": difficulty_counts,
    }

    return render(
        request,
        "sheets/sheet_detail.html",
        context
    )


# =====================================================
# 3. TOGGLE QUESTION PROGRESS
# =====================================================

@login_required
def toggle_question_progress(request, question_id):

    if request.method != "POST":
        return redirect("sheet_list")

    question = get_object_or_404(
        Question,
        id=question_id,
        is_active=True,
        sheet__is_published=True
    )

    progress, created = QuestionProgress.objects.get_or_create(
        user=request.user,
        question=question
    )

    # Toggle solved status

    progress.is_solved = not progress.is_solved

    progress.solved_at = (
        timezone.now()
        if progress.is_solved
        else None
    )

    progress.save()

    if progress.is_solved:
        messages.success(
            request,
            "Question marked as solved!"
        )
    else:
        messages.info(
            request,
            "Question marked as unsolved."
        )

    return redirect(
        "sheet_detail",
        slug=question.sheet.slug
    )


# =====================================================
# 4. PROGRESS DASHBOARD
# =====================================================

@login_required
def progress_dashboard(request):

    # Overall statistics

    total_questions = Question.objects.filter(
        is_active=True,
        sheet__is_published=True
    ).count()

    solved_progress = QuestionProgress.objects.filter(
        user=request.user,
        is_solved=True,
        question__is_active=True,
        question__sheet__is_published=True
    )

    solved_count = solved_progress.count()

    remaining_questions = total_questions - solved_count

    progress_percent = (
        round((solved_count / total_questions) * 100)
        if total_questions > 0 else 0
    )

    # Difficulty-wise performance

    difficulty_stats = {}

    for difficulty in ["Easy", "Medium", "Hard"]:

        total = Question.objects.filter(
            is_active=True,
            sheet__is_published=True,
            difficulty=difficulty
        ).count()

        solved = solved_progress.filter(
            question__difficulty=difficulty
        ).count()

        remaining = total - solved

        percent = (
            round((solved / total) * 100)
            if total > 0 else 0
        )

        difficulty_stats[difficulty] = {
            "total": total,
            "solved": solved,
            "remaining": remaining,
            "percent": percent,
        }

    # Topic-wise performance in Striver's sequence

    categories = (
        Category.objects
        .filter(
            questions__is_active=True,
            questions__sheet__is_published=True
        )
        .distinct()
        .annotate(
            topic_position=get_category_ordering()
        )
        .order_by(
            "topic_position",
            "name"
        )
    )

    topic_stats = []

    for category in categories:

        total = Question.objects.filter(
            category=category,
            is_active=True,
            sheet__is_published=True
        ).count()

        solved = solved_progress.filter(
            question__category=category
        ).count()

        remaining = total - solved

        percent = (
            round((solved / total) * 100)
            if total > 0 else 0
        )

        topic_stats.append({
            "name": category.name,
            "total": total,
            "solved": solved,
            "remaining": remaining,
            "percent": percent,
        })

    context = {
        "total_questions": total_questions,
        "solved_count": solved_count,
        "remaining_questions": remaining_questions,
        "progress_percent": progress_percent,
        "difficulty_stats": difficulty_stats,
        "topic_stats": topic_stats,
    }

    return render(
        request,
        "sheets/progress_dashboard.html",
        context
    )
