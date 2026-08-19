from django.contrib import admin
from .models import UserProfile, SessionRecord

# Register your models here.

from .models import PhysicalHealth
admin.site.register(PhysicalHealth)

from .models import Exercise
admin.site.register(Exercise)

@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'points', 'streak', 'last_activity', 'last_session_date')


@admin.register(SessionRecord)
class SessionRecordAdmin(admin.ModelAdmin):
    list_display = ('user', 'date', 'points_earned', 'created_at')
    list_filter = ('date', 'user')
    search_fields = ('user__username',)


from .models import ExercisePlan, PlanItem

admin.site.register(ExercisePlan)
admin.site.register(PlanItem)

from .models import DailyExerciseChallenge, DailyExerciseChallengeLog

admin.site.register(DailyExerciseChallenge)
admin.site.register(DailyExerciseChallengeLog)

from .models import ChallengeMaster, UserChallengeLog

admin.site.register(ChallengeMaster)
admin.site.register(UserChallengeLog)

from .models import UserFitnessProfile

@admin.register(UserFitnessProfile)
class UserFitnessProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'age', 'gender', 'bmi', 'experience', 'fitness_goal', 'completed', 'created_at')
    list_filter = ('gender', 'experience', 'fitness_goal', 'completed')
    search_fields = ('user__username', 'user__email')
    readonly_fields = ('bmi', 'created_at', 'updated_at')
