from django.db import models
from django.contrib.auth.models import AbstractUser
from django.conf import settings


class WorkerProfile(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    experience_years = models.IntegerField(default=0)
    bio = models.TextField()
    service_area = models.CharField(max_length=200)
    is_available = models.BooleanField(default=True)
    average_rating = models.FloatField(default=0)
    total_jobs_completed = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.user.username
    
class WorkerSkill(models.Model):
    worker = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    service = models.ForeignKey("adminapp.Service", on_delete=models.CASCADE)
    skill_level = models.CharField(max_length=50)
    def __str__(self):
        return self.skill_level
    
class WorkerAvailability(models.Model):
    worker = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    available_date = models.DateField()
    start_time = models.TimeField()
    end_time = models.TimeField()
    is_booked = models.BooleanField(default=False)
    
class WorkerEarning(models.Model):
    worker = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    total_earning = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    monthly_earning = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    last_updated = models.DateTimeField(auto_now=True)
    
