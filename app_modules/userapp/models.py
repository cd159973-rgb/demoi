# Userapp models

from django.db import models
from django.contrib.auth.models import AbstractUser
from decimal import Decimal



class CustomUser(AbstractUser):
    ROLE_CHOICES = (
        ('ADMIN', 'Admin'),
        ('USER', 'User'),
        ('WORKER', 'Worker'),
    )
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)
    role = models.CharField(max_length=10, choices=ROLE_CHOICES)
    profile_image = models.ImageField(upload_to='profile/', null=True, blank=True)
    address = models.TextField()
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    pincode = models.CharField(max_length=10)
    is_verified = models.BooleanField(default=False)
    is_approved = models.BooleanField(default=False)
    is_face_registered = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.username
    

    

class UserNotification(models.Model):
    user_id = models.IntegerField()
    title = models.CharField(max_length=200)
    message = models.TextField()
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
    
class SupportTicket(models.Model):
    STATUS_CHOICES = (
        ('OPEN', 'Open'),
        ('IN_PROGRESS', 'In Progress'),
        ('CLOSED', 'Closed'),
    )
    user_id = models.IntegerField()
    subject = models.CharField(max_length=200)
    description = models.TextField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='OPEN')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.subject
    
class Review(models.Model):
    booking = models.ForeignKey('adminapp.Booking', on_delete=models.CASCADE)
    user = models.ForeignKey('userapp.CustomUser', on_delete=models.CASCADE)
    worker = models.ForeignKey('userapp.CustomUser', related_name='worker_reviews', on_delete=models.CASCADE)

    rating = models.IntegerField()
    review_text = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.rating}★"
    
class UserWallet(models.Model):
    user_id = models.IntegerField()
    balance = models.DecimalField(max_digits=10, decimal_places=2, default=Decimal('0.00'))
    last_updated = models.DateTimeField(auto_now=True)

    def __str__(self):
        return str(self.user_id)
    
class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15, blank=True, null=True)
    email = models.EmailField()
    subject = models.CharField(max_length=100)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
    

class JobApplication(models.Model):
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    job_title = models.CharField(max_length=200)
    resume = models.FileField(upload_to='resumes/')
    cover_letter = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.job_title


class WorkerApplication(models.Model):
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    skills = models.CharField(max_length=200)
    experience = models.IntegerField()
    document = models.FileField(upload_to='worker_docs/')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.skills