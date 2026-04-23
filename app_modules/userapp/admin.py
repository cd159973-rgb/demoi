from django.contrib import admin
from .models import CustomUser, JobApplication, UserNotification, SupportTicket, Review, UserWallet, WorkerApplication

# Register your models here.

@admin.action(description="Approve selected workers")
def approve_workers(modeladmin, request, queryset):
    queryset.update(is_approved=True)

@admin.action(description="Reject selected workers")
def reject_workers(modeladmin, request, queryset):
    queryset.update(is_approved=False)

# CustomUser Admin
class CustomUserAdmin(admin.ModelAdmin):
    list_display = ('id', 'username', 'email', 'role', 'phone', 'city', 'is_verified', 'created_at','is_approved')
    list_filter = ('role', 'is_verified', 'is_face_registered', 'created_at','is_approved')
    search_fields = ('username', 'email', 'phone', 'city')
    ordering = ('-created_at',)
    actions = [approve_workers, reject_workers]

# UserNotification Admin
class UserNotificationAdmin(admin.ModelAdmin):
    list_display = ('id', 'user_id', 'title', 'is_read', 'created_at')
    list_filter = ('is_read', 'created_at')
    search_fields = ('title', 'message')


# SupportTicket Admin
class SupportTicketAdmin(admin.ModelAdmin):
    list_display = ('id', 'user_id', 'subject', 'status', 'created_at')
    list_filter = ('status', 'created_at')
    search_fields = ('subject', 'description')


# Review Admin
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('id', 'booking_id', 'user_id', 'worker_id', 'rating', 'created_at')
    list_filter = ('rating', 'created_at')


# UserWallet Admin
class UserWalletAdmin(admin.ModelAdmin):
    list_display = ('id', 'user_id', 'balance', 'last_updated')
    search_fields = ('user_id',)



# Register models
admin.site.register(CustomUser, CustomUserAdmin)
admin.site.register(UserNotification, UserNotificationAdmin)
admin.site.register(SupportTicket, SupportTicketAdmin)
admin.site.register(Review, ReviewAdmin)
admin.site.register(UserWallet, UserWalletAdmin)
admin.site.register(JobApplication)
admin.site.register(WorkerApplication)