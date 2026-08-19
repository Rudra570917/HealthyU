import os
import subprocess
import glob

def run(cmd):
    return subprocess.check_output(cmd, shell=True, text=True).strip()

def commit_files(files, message):
    if not files: return
    # Add files
    for f in files:
        if os.path.exists(f):
            subprocess.run(f'git add "{f}"', shell=True)
    # Commit
    subprocess.run(f'git commit -m "{message}"', shell=True)

print("Uncommitting root commit...")
subprocess.run("git update-ref -d HEAD", shell=True)

print("Renaming branch to main...")
subprocess.run("git branch -M main", shell=True)

# Grouping files logically
groups = [
    ("Initial Django Setup", [
        "HealthyU/manage.py",
        "HealthyU/HealthyU/__init__.py",
        "HealthyU/HealthyU/asgi.py",
        "HealthyU/HealthyU/settings.py",
        "HealthyU/HealthyU/urls.py",
        "HealthyU/HealthyU/wsgi.py",
        "manage.py"
    ]),
    ("Project Documentation & Requirements", [
        "README.md",
        "requirements.txt",
        ".gitignore"
    ]),
    ("Tracker App Initialization", [
        "HealthyU/tracker/__init__.py",
        "HealthyU/tracker/apps.py",
        "HealthyU/tracker/admin.py",
        "HealthyU/tracker/urls.py",
        "HealthyU/tracker/tests.py"
    ]),
    ("Database Models", [
        "HealthyU/tracker/models.py",
        "HealthyU/tracker/signals.py"
    ]),
    ("Initial Migrations", [
        "HealthyU/tracker/migrations/__init__.py",
        "HealthyU/tracker/migrations/0001_initial.py",
        "HealthyU/tracker/migrations/0002_exercise.py",
        "HealthyU/tracker/migrations/0003_userprofile.py"
    ]),
    ("Additional Migrations Part 1", [
        "HealthyU/tracker/migrations/0004_remove_last_active_date_userprofile_last_activity.py",
        "HealthyU/tracker/migrations/0005_exerciseplan_planitem.py",
        "HealthyU/tracker/migrations/0006_alter_exerciseplan_user.py",
        "HealthyU/tracker/migrations/0007_userprofile_last_session_date_and_more.py",
        "HealthyU/tracker/migrations/0008_remove_userprofile_session_completed_today_sessionrecord.py"
    ]),
    ("Additional Migrations Part 2", [
        "HealthyU/tracker/migrations/0008_userprofile_session_saved_today.py",
        "HealthyU/tracker/migrations/0009_alter_userprofile_last_activity.py",
        "HealthyU/tracker/migrations/0009_dailyprogress.py",
        "HealthyU/tracker/migrations/0010_merge_20260210_2217.py"
    ]),
    ("Final Migrations", [
        "HealthyU/tracker/migrations/0011_dailyexercisechallenge_dailyexercisechallengelog.py",
        "HealthyU/tracker/migrations/0012_challengemaster_userchallengelog.py",
        "HealthyU/tracker/migrations/0013_pointstransaction.py",
        "HealthyU/tracker/migrations/0014_userfitnessprofile.py",
        "HealthyU/tracker/migrations/0015_exerciseplan_plan_type.py",
        "HealthyU/tracker/migrations/0016_alter_exerciseplan_plan_type.py",
        "HealthyU/tracker/migrations/0017_alter_exerciseplan_plan_type.py",
        "HealthyU/tracker/migrations/0018_planitem_description.py",
        "HealthyU/tracker/migrations/0019_fix_challenge_uniqueness.py"
    ]),
    ("Core Utilities & Context Processors", [
        "HealthyU/tracker/utils.py",
        "HealthyU/tracker/context_processors.py"
    ]),
    ("Core Views", [
        "HealthyU/tracker/views.py"
    ]),
    ("Base Templates and UI Components", [
        "HealthyU/tracker/templates/tracker/base.html",
        "HealthyU/tracker/templates/tracker/partials/navbar.html",
        "HealthyU/tracker/templates/tracker/partials/footer.html",
        "HealthyU/tracker/templates/404.html"
    ]),
    ("Global CSS and Assets", [
        "HealthyU/tracker/static/tracker/css/base.css",
        "HealthyU/tracker/static/tracker/css/style.css",
        "HealthyU/tracker/static/tracker/css/navbar.css",
        "HealthyU/tracker/static/tracker/css/footer.css",
        "HealthyU/tracker/static/tracker/js/main.js",
        "HealthyU/tracker/static/tracker/js/navbar.js"
    ]),
    ("Authentication Templates & Styles", [
        "HealthyU/tracker/templates/tracker/auth/login.html",
        "HealthyU/tracker/templates/tracker/auth/signup.html",
        "HealthyU/tracker/static/tracker/css/pages/auth/login.css",
        "HealthyU/tracker/static/tracker/css/pages/auth/signup.css",
        "HealthyU/tracker/static/tracker/js/pages/auth/login.js",
        "HealthyU/tracker/static/tracker/js/pages/auth/signup.js"
    ]),
    ("Home Page & Dashboard", [
        "HealthyU/tracker/templates/tracker/home/home.html",
        "HealthyU/tracker/static/tracker/css/pages/home/home.css",
        "HealthyU/tracker/static/tracker/js/pages/home/home.js"
    ]),
    ("User Profile & Onboarding", [
        "HealthyU/tracker/templates/tracker/profile/profile.html",
        "HealthyU/tracker/templates/tracker/onboarding/fitness_onboarding.html",
        "HealthyU/tracker/templates/tracker/onboarding/plan_selection.html",
        "HealthyU/tracker/static/tracker/css/pages/profile/profile.css",
        "HealthyU/tracker/static/tracker/css/pages/onboarding/fitness_onboarding.css",
        "HealthyU/tracker/static/tracker/css/pages/onboarding/plan_selection.css",
        "HealthyU/tracker/static/tracker/js/pages/onboarding/fitness_onboarding.js"
    ]),
    ("Exercise Plans & Details", [
        "HealthyU/tracker/templates/tracker/plan/create_plan.html",
        "HealthyU/tracker/templates/tracker/plan/view_plan.html",
        "HealthyU/tracker/templates/tracker/plan/weekly_schedule.html",
        "HealthyU/test_view_plan.html",
        "HealthyU/tracker/static/tracker/css/plans.css",
        "HealthyU/tracker/static/tracker/css/pages/plan/create_plan.css",
        "HealthyU/tracker/static/tracker/css/pages/plan/create_plan_new.css",
        "HealthyU/tracker/static/tracker/css/pages/plan/view_plan.css",
        "HealthyU/tracker/static/tracker/css/pages/plan/view_plan_new.css",
        "HealthyU/tracker/static/tracker/css/pages/plan/weekly_schedule.css",
        "HealthyU/tracker/static/tracker/js/pages/plan/create_plan.js"
    ]),
    ("Pre-made Workout Plans", [
        "HealthyU/tracker/templates/tracker/plans/advanced_plan.html",
        "HealthyU/tracker/templates/tracker/plans/beginner_plan.html",
        "HealthyU/tracker/templates/tracker/plans/six_week_plan.html",
        "HealthyU/tracker/templates/tracker/plans/workout_plans.html"
    ]),
    ("Challenges System", [
        "HealthyU/seed_challenges.py",
        "HealthyU/tracker/templates/tracker/challenges/challenges.html",
        "HealthyU/tracker/templates/tracker/challenges/challenge_session.html",
        "HealthyU/tracker/static/tracker/css/pages/challenges/challenges.css",
        "HealthyU/tracker/static/tracker/css/pages/challenges/challenge_session.css",
        "HealthyU/tracker/static/tracker/js/pages/challenges/challenges.js",
        "HealthyU/tracker/static/tracker/js/pages/challenges/challenge_session.js"
    ]),
    ("Session Tracking & Reports", [
        "HealthyU/tracker/templates/tracker/session/today_session.html",
        "HealthyU/tracker/templates/tracker/session/session_report.html",
        "HealthyU/tracker/templates/tracker/session/review_session.html",
        "HealthyU/tracker/static/tracker/css/pages/session/today_session.css",
        "HealthyU/tracker/static/tracker/css/pages/session/today_session_new.css",
        "HealthyU/tracker/static/tracker/css/pages/session/session_report.css",
        "HealthyU/tracker/static/tracker/js/pages/session/today_session.js",
        "HealthyU/tracker/static/tracker/js/pages/session/session_report.js",
        "HealthyU/tracker/static/tracker/js/pages/session/review_session.js"
    ]),
    ("Rewards, Progress, & Specific Workouts", [
        "HealthyU/tracker/templates/tracker/progress/show_progress.html",
        "HealthyU/tracker/templates/tracker/rewards/points.html",
        "HealthyU/tracker/templates/tracker/rewards/streak.html",
        "HealthyU/tracker/templates/tracker/workouts/workout_detail.html",
        "HealthyU/tracker/templates/tracker/yoga/yoga_detail.html",
        "HealthyU/tracker/templates/tracker/meditation/meditation_detail.html",
        "HealthyU/tracker/static/tracker/css/pages/progress/show_progress.css",
        "HealthyU/tracker/static/tracker/css/pages/rewards/points.css",
        "HealthyU/tracker/static/tracker/css/pages/rewards/streak.css",
        "HealthyU/tracker/static/tracker/css/components/detail_page.css",
        "HealthyU/tracker/static/tracker/js/pages/progress/show_progress.js"
    ])
]

# Process groups
for msg, files in groups:
    commit_files(files, msg)

# Commit anything that was missed
subprocess.run('git add .', shell=True)
subprocess.run('git commit -m "Finalizing remaining project files and assets"', shell=True)

print("Successfully chunked repository into ~20 commits.")
