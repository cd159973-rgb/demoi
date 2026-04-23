from django.contrib import admin
from .models import ServiceCategory, Service, Booking, Invoice, Payment, SubService


# Register your models here.

class SubServiceInline(admin.TabularInline):
    model = SubService
    extra = 1

class ServiceAdmin(admin.ModelAdmin):
    inlines = [SubServiceInline]

admin.site.register(ServiceCategory)
admin.site.register(Service, ServiceAdmin)
admin.site.register(Booking)
admin.site.register(Invoice)
admin.site.register(Payment)