from django.contrib import admin
from .models import WorkerProfile, WorkerSkill, WorkerAvailability, WorkerEarning

# Register your models here.


# ==============================
# WORKER PROFILE ADMIN
# ==============================
@admin.register(WorkerProfile)
class WorkerProfileAdmin(admin.ModelAdmin):
    list_display = [
        'user',
        'experience_years',
        'bio',
        'service_area',
        'is_available',
        'average_rating',
        'total_jobs_completed',
        'created_at'
    ]
    search_fields = ['user__username', 'phone']
    list_filter = ['is_available', 'created_at']


# ==============================
# WORKER SKILL ADMIN
# ==============================
@admin.register(WorkerSkill)
class WorkerSkillAdmin(admin.ModelAdmin):
    list_display = ['worker', 'service', 'skill_level']
    search_fields = ['worker__username', 'service__name']
    list_filter = ['service']


# ==============================
# WORKER AVAILABILITY ADMIN
# ==============================
@admin.register(WorkerAvailability)
class WorkerAvailabilityAdmin(admin.ModelAdmin):
    list_display = [
        'worker',
        'available_date',
        'start_time',
        'end_time',
        'is_booked'
    ]
    list_filter = ['available_date', 'is_booked']
    search_fields = ['worker__username']


# ==============================
# WORKER EARNING ADMIN
# ==============================
@admin.register(WorkerEarning)
class WorkerEarningAdmin(admin.ModelAdmin):
    list_display = [
        'worker',
        'total_earning',
        'monthly_earning',
        'last_updated'
    ]
    search_fields = ['worker__username']