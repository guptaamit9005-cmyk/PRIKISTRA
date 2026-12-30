
from datetime import timedelta

from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.db.models import Count, Q
from django.shortcuts import render, redirect
from django.utils import timezone

from sheets.models import Sheet, Question, QuestionProgress


# =====================================================
# 1. REGISTER
# =====================================================

def register_view(request):

    if request.method == "POST":

        form = UserCreationForm(request.POST)

        if form.is_valid():

            user = form.save()
            login(request, user)

            return redirect("dashboard")

    else:
        form = UserCreationForm()

    return render(
        request,
        "accounts/register.html",
        {"form": form}
    )


# =====================================================
# 2. LOGIN
# =====================================================

def login_view(request):

    if request.method == "POST":

        form = AuthenticationForm(
            request,
            data=request.POST
        )

        if form.is_valid():

            user = form.get_user()
            login(request, user)

            return redirect("dashboard")

    else:
        form = AuthenticationForm()

    return render(
        request,
        "accounts/login.html",
        {"form": form}
    )


# =====================================================
# 3. LOGOUT
# =====================================================

def logout_view(request):

    if request.method == "POST":
        logout(request)

    return redirect("home")


# =====================================================
# 4. DASHBOARD
# =====================================================

@login_required
def dashboard_view(request):

    user = request.user

    # -----------------------------------------------
    # Published sheets with question statistics
    # IMPORTANT: Do not use total_questions as an
    # annotation name because it is a model property.
    # -----------------------------------------------

    sheets = (
        Sheet.objects
        .filter(is_published=True)
        .annotate(
            question_total=Count(
                "questions",
                filter=Q(
                    questions__is_active=True
                ),
                distinct=True
            ),

            solved_total=Count(
                "questions__student_progress",
                filter=Q(
                    questions__is_active=True,
                    questions__student_progress__user=user,
                    questions__student_progress__is_solved=True
                ),
                distinct=True
            )
        )
        .order_by("sort_order", "id")
    )

    # -----------------------------------------------
    # Overall statistics
    # -----------------------------------------------

    total_sheets = sheets.count()

    total_questions = Question.objects.filter(
        is_active=True,
        sheet__is_published=True
    ).count()

    solved_count = QuestionProgress.objects.filter(
        user=user,
        is_solved=True,
        question__is_active=True,
        question__sheet__is_published=True
    ).count()

    remaining_questions = max(
        total_questions - solved_count,
        0
    )

    overall_progress = (
        round(
            solved_count / total_questions * 100
        )
        if total_questions > 0 else 0
    )

    # -----------------------------------------------
    # Track configuration
    # -----------------------------------------------

    track_config = [

        {
            "code": "DSA",
            "name": "Data Structures & Algorithms",
            "short_name": "DSA",
            "icon": "</>",
            "description": "Build problem-solving skills through coding practice."
        },

        {
            "code": "CORE_CS",
            "name": "Core Computer Science",
            "short_name": "Core CS",
            "icon": "DB",
            "description": "Strengthen DBMS, OS, Networks and OOP concepts."
        },

        {
            "code": "SYSTEM_DESIGN",
            "name": "System Design",
            "short_name": "System Design",
            "icon": "SD",
            "description": "Learn architecture and scalable application design."
        },

    ]

    track_stats = []

    for track in track_config:

        track_sheets = [
            sheet for sheet in sheets
            if sheet.track == track["code"]
        ]

        track_total_questions = sum(
            sheet.question_total
            for sheet in track_sheets
        )

        track_solved_questions = sum(
            sheet.solved_total
            for sheet in track_sheets
        )

        track_percent = (
            round(
                track_solved_questions /
                track_total_questions * 100
            )
            if track_total_questions > 0 else 0
        )

        track_stats.append({

            **track,

            "total_sheets": len(track_sheets),

            "total_questions": track_total_questions,

            "solved_questions": track_solved_questions,

            "progress": track_percent,

        })

    # -----------------------------------------------
    # DSA sheets
    # -----------------------------------------------

    dsa_sheets = [
        sheet for sheet in sheets
        if sheet.track == "DSA"
    ][:8]

    # -----------------------------------------------
    # Core CS sheets
    # -----------------------------------------------

    core_sheets = [
        sheet for sheet in sheets
        if sheet.track == "CORE_CS"
    ][:5]

    # -----------------------------------------------
    # System Design sheets
    # -----------------------------------------------

    system_design_sheets = [
        sheet for sheet in sheets
        if sheet.track == "SYSTEM_DESIGN"
    ][:5]

    # -----------------------------------------------
    # Recent solved activity
    # -----------------------------------------------

    recent_activity = (
        QuestionProgress.objects
        .filter(
            user=user,
            is_solved=True,
            question__is_active=True,
            question__sheet__is_published=True,
            solved_at__isnull=False
        )
        .select_related(
            "question",
            "question__sheet"
        )
        .order_by("-solved_at")[:5]
    )

    # -----------------------------------------------
    # Continue learning
    # -----------------------------------------------

    latest_progress = (
        QuestionProgress.objects
        .filter(
            user=user,
            is_solved=True,
            question__is_active=True,
            question__sheet__is_published=True
        )
        .select_related(
            "question",
            "question__sheet"
        )
        .order_by("-solved_at")
        .first()
    )

    continue_sheet = None

    if latest_progress:

        continue_sheet = latest_progress.question.sheet

    elif dsa_sheets:

        continue_sheet = dsa_sheets[0]

    # -----------------------------------------------
    # Dashboard context
    # -----------------------------------------------

    context = {

        "dashboard_user": user,

        "total_sheets": total_sheets,

        "total_questions": total_questions,

        "solved_count": solved_count,

        "remaining_questions": remaining_questions,

        "overall_progress": overall_progress,

        "track_stats": track_stats,

        "dsa_sheets": dsa_sheets,

        "core_sheets": core_sheets,

        "system_design_sheets": system_design_sheets,

        "continue_sheet": continue_sheet,

        "recent_activity": recent_activity,

    }

    return render(
        request,
        "dashboard.html",
        context
    )


# =====================================================
# 5. PROFILE
# =====================================================

@login_required
def profile_view(request):

    user = request.user

    today = timezone.localdate()

    start_date = today - timedelta(days=364)

    # -----------------------------------------------
    # Solved question activity
    # -----------------------------------------------

    solved_progress = QuestionProgress.objects.filter(
        user=user,
        is_solved=True,
        solved_at__isnull=False,
        question__is_active=True,
        question__sheet__is_published=True
    )

    activity_data = {}

    progress_records = solved_progress.filter(
        solved_at__date__gte=start_date,
        solved_at__date__lte=today
    ).values_list("solved_at", flat=True)

    for solved_at in progress_records:

        local_date = timezone.localtime(
            solved_at
        ).date()

        activity_data[local_date] = (
            activity_data.get(local_date, 0) + 1
        )

    # -----------------------------------------------
    # Generate heatmap
    # -----------------------------------------------

    heatmap_data = []

    for day_number in range(365):

        current_date = start_date + timedelta(
            days=day_number
        )

        count = activity_data.get(
            current_date,
            0
        )

        if count == 0:
            level = 0
        elif count <= 2:
            level = 1
        elif count <= 4:
            level = 2
        elif count <= 6:
            level = 3
        else:
            level = 4

        heatmap_data.append({

            "date": current_date,

            "count": count,

            "level": level,

        })

    # -----------------------------------------------
    # Contributions and active days
    # -----------------------------------------------

    contributions = sum(
        activity_data.values()
    )

    active_days = len(activity_data)

    # -----------------------------------------------
    # Best streak
    # -----------------------------------------------

    all_activity_dates = sorted(
        set(
            timezone.localtime(item).date()
            for item in solved_progress.values_list(
                "solved_at",
                flat=True
            )
        )
    )

    best_streak = 0

    current_streak = 0

    previous_date = None

    for activity_date in all_activity_dates:

        if previous_date is not None:

            difference = (
                activity_date - previous_date
            ).days

            if difference == 1:
                current_streak += 1
            else:
                current_streak = 1

        else:
            current_streak = 1

        best_streak = max(
            best_streak,
            current_streak
        )

        previous_date = activity_date

    # -----------------------------------------------
    # Current streak
    # -----------------------------------------------

    current_streak_value = 0

    if all_activity_dates:

        last_activity = all_activity_dates[-1]

        if (today - last_activity).days <= 1:

            current_streak_value = 1

            check_date = last_activity - timedelta(days=1)

            for activity_date in reversed(
                all_activity_dates[:-1]
            ):

                if activity_date == check_date:

                    current_streak_value += 1

                    check_date -= timedelta(days=1)

                elif activity_date < check_date:

                    break

    # -----------------------------------------------
    # Badges
    # -----------------------------------------------

    badges = [

        {
            "name": "First Step",
            "description": "Solve your first question",
            "icon": "🌱",
            "earned": contributions >= 1,
        },

        {
            "name": "Problem Solver",
            "description": "Solve 50 questions",
            "icon": "💻",
            "earned": contributions >= 50,
        },

        {
            "name": "Century Club",
            "description": "Solve 100 questions",
            "icon": "🏆",
            "earned": contributions >= 100,
        },

        {
            "name": "7 Day Streak",
            "description": "Maintain a 7-day streak",
            "icon": "🔥",
            "earned": best_streak >= 7,
        },

        {
            "name": "Consistency Master",
            "description": "Maintain a 30-day streak",
            "icon": "⚡",
            "earned": best_streak >= 30,
        },

    ]

    earned_badges = sum(
        1 for badge in badges
        if badge["earned"]
    )

    # -----------------------------------------------
    # Profile context
    # -----------------------------------------------

    context = {

        "profile_user": user,

        "heatmap_data": heatmap_data,

        "contributions": contributions,

        "active_days": active_days,

        "best_streak": best_streak,

        "current_streak": current_streak_value,

        "contest_count": 0,

        "badges": badges,

        "earned_badges": earned_badges,

        "total_badges": len(badges),

        "profile_joined": user.date_joined,

    }

    return render(
        request,
        "accounts/profile.html",
        context
    )
