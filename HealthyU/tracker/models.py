from django.db import models
from django.contrib.auth.models import User

class PhysicalHealth(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    steps = models.IntegerField()
    calories = models.IntegerField()
    sleep_hours = models.FloatField()
    date = models.DateField(auto_now_add=True)

    def __str__(self):
        return str(self.user)
    

class Exercise(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()

    def __str__(self):
        return self.name
    

class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    points = models.IntegerField(default=0)
    streak = models.IntegerField(default=0)
    last_activity = models.DateTimeField(null=True, blank=True)
    last_session_date = models.DateField(null=True, blank=True)
    last_session_report = models.JSONField(null=True, blank=True)
    session_saved_today = models.BooleanField(default=False)
    session_completed_today = models.BooleanField(default=False)

    def __str__(self):
        return self.user.username


class SessionRecord(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="session_records")
    date = models.DateField()
    report = models.JSONField()
    points_earned = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.user.username} - {self.date}"
    
    class Meta:
        unique_together = ('user', 'date')
        ordering = ['-date']


class ExercisePlan(models.Model):
    PLAN_TYPE_CHOICES = [
        ("manual", "Manual Plan"),
        ("customized", "Customized Plan"),
    ]
    
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    plan_type = models.CharField(max_length=20, choices=PLAN_TYPE_CHOICES, default="manual")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} plan ({self.created_at.date()})"


class PlanItem(models.Model):
    CATEGORY_CHOICES = [
        ("Physical Exercise", "Physical Exercise"),
        ("Yoga", "Yoga"),
        ("Meditation", "Meditation"),
    ]

    plan = models.ForeignKey(ExercisePlan, on_delete=models.CASCADE, related_name="items")
    name = models.CharField(max_length=100)
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    value = models.IntegerField()  # frequency or minutes
    unit = models.CharField(max_length=10)  # "freq" or "min"
    description = models.TextField(blank=True, default="")

    def __str__(self):
        return f"{self.name} ({self.category})"
    

class DailyProgress(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    date = models.DateField()
    progress = models.IntegerField(default=0)   # 0-100
    points = models.IntegerField(default=0)     # points earned that day

    class Meta:
        unique_together = ("user", "date")
        ordering = ["date"]

    def __str__(self):
        return f"{self.user.username} - {self.date} ({self.progress}%)"


from django.utils import timezone

class DailyExerciseChallenge(models.Model):
    """
    10 challenges per user, created from user's PlanItem (Physical Exercise).
    day_number: 1..10
    """
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="exercise_challenges")
    plan_item = models.ForeignKey("PlanItem", on_delete=models.CASCADE)
    day_number = models.IntegerField()  # 1..10

    class Meta:
        unique_together = ("user", "day_number")
        ordering = ["day_number"]

    def __str__(self):
        return f"{self.user.username} Day {self.day_number}: {self.plan_item.name}"


class DailyExerciseChallengeLog(models.Model):
    """
    Stores completion/skip for each day challenge.
    """
    STATUS_CHOICES = [
        ("completed", "Completed"),
        ("skipped", "Skipped"),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    challenge = models.ForeignKey(DailyExerciseChallenge, on_delete=models.CASCADE)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES)
    date = models.DateField(default=timezone.localdate)

    class Meta:
        unique_together = ("user", "challenge")
        ordering = ["-date"]

    def __str__(self):
        return f"{self.user.username} - {self.challenge.day_number} - {self.status}"

from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

class ChallengeMaster(models.Model):
    """
    Global 10 challenges. Not user-specific. Visible to everyone.
    """
    day_number = models.IntegerField(unique=True)  # 1..10
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)

    value = models.IntegerField(default=10)  # e.g. 10 reps or 5 mins
    unit = models.CharField(max_length=20, default="freq")  # "freq" or "min"

    steps = models.JSONField(default=list)  # list of step strings
    reward_points = models.IntegerField(default=50)

    class Meta:
        ordering = ["day_number"]

    def __str__(self):
        return f"Day {self.day_number} - {self.title}"


class UserChallengeLog(models.Model):
    """
    Only for logged-in users: completion tracking.
    One challenge completion per user per calendar day (enforced by unique_together).
    The same challenge CAN be completed again on a future day.
    """
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    challenge = models.ForeignKey(ChallengeMaster, on_delete=models.CASCADE)
    status = models.CharField(max_length=20, choices=[("completed", "Completed")])
    date = models.DateField(default=timezone.localdate)
    points_earned = models.IntegerField(default=0)

    class Meta:
        unique_together = ("user", "date")   # ONE challenge per user per calendar day
        ordering = ["-date"]

    def __str__(self):
        return f"{self.user.username} - {self.challenge.title} - {self.date} - {self.status}"

from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

class PointsTransaction(models.Model):
    SOURCE_CHOICES = [
        ("session", "Session"),
        ("challenge", "Challenge"),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="points_transactions")
    date = models.DateTimeField(default=timezone.now)

    points = models.IntegerField()  # +50 etc (can be negative later if you want)
    source = models.CharField(max_length=20, choices=SOURCE_CHOICES)

    note = models.CharField(max_length=255, blank=True, default="")

    class Meta:
        ordering = ["-date"]

    def __str__(self):
        return f"{self.user.username} {self.points} ({self.source})"


class UserFitnessProfile(models.Model):
    GENDER_CHOICES = [
        ("male", "Male"),
        ("female", "Female"),
        ("other", "Other"),
    ]
    
    EXPERIENCE_CHOICES = [
        ("beginner", "Beginner (No Experience)"),
        ("intermediate", "Intermediate (1 Year)"),
        ("advanced", "Advanced (2+ Years)"),
    ]
    
    GOAL_CHOICES = [
        ("fat_loss", "Fat Loss"),
        ("muscle_gain", "Muscle Gain"),
        ("maintenance", "Maintenance"),
    ]
    
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="fitness_profile")
    
    # Physical metrics
    height = models.FloatField(help_text="Height in cm")
    weight = models.FloatField(help_text="Weight in kg")
    age = models.IntegerField()
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES)
    bmi = models.FloatField(null=True, blank=True)
    
    # Fitness background
    experience = models.CharField(max_length=20, choices=EXPERIENCE_CHOICES)
    
    # Injuries (stored as comma-separated values)
    injuries = models.CharField(max_length=200, blank=True, help_text="Comma-separated: shoulder,leg,back,knee")
    
    # Goals
    fitness_goal = models.CharField(max_length=20, choices=GOAL_CHOICES)
    
    # Weekly schedule (stored as comma-separated day numbers: 0=Mon, 6=Sun)
    weekly_schedule = models.CharField(max_length=50, help_text="Comma-separated day numbers")
    
    # Metadata
    completed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.user.username} - Fitness Profile"
    
    def calculate_bmi(self):
        """Calculate BMI from height and weight"""
        if self.height and self.weight:
            height_m = self.height / 100  # convert cm to meters
            self.bmi = round(self.weight / (height_m ** 2), 2)
        return self.bmi
    
    def get_bmi_category(self):
        """Get BMI category"""
        if not self.bmi:
            return "Unknown"
        if self.bmi < 18.5:
            return "Underweight"
        elif self.bmi < 25:
            return "Normal"
        elif self.bmi < 30:
            return "Overweight"
        else:
            return "Obese"
    
    def get_injuries_list(self):
        """Return injuries as a list"""
        if not self.injuries:
            return []
        return [i.strip() for i in self.injuries.split(",") if i.strip()]
    
    def get_schedule_days(self):
        """Return schedule days as a list of integers"""
        if not self.weekly_schedule:
            return []
        return [int(d.strip()) for d in self.weekly_schedule.split(",") if d.strip()]
