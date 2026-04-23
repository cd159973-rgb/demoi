from django import forms
from .models import WorkerProfile, WorkerSkill, WorkerAvailability, WorkerEarning


# ==============================
# WORKER PROFILE FORM
# ==============================
class WorkerProfileForm(forms.ModelForm):
    class Meta:
        model = WorkerProfile
        fields = [
            'phone',
            'profile_image',
            'id_proof',
            'experience_years',
            'bio',
            'service_area',
            'is_available'
        ]

        widgets = {
            'phone': forms.TextInput(attrs={'class': 'form-control'}),
            'experience_years': forms.NumberInput(attrs={'class': 'form-control'}),
            'bio': forms.Textarea(attrs={'class': 'form-control'}),
            'service_area': forms.TextInput(attrs={'class': 'form-control'}),
        }


# ==============================
# WORKER SKILL FORM
# ==============================
class WorkerSkillForm(forms.ModelForm):
    class Meta:
        model = WorkerSkill
        fields = ['service', 'skill_level']

        widgets = {
            'service': forms.Select(attrs={'class': 'form-control'}),
            'skill_level': forms.TextInput(attrs={'class': 'form-control'}),
        }


# ==============================
# WORKER AVAILABILITY FORM
# ==============================
class WorkerAvailabilityForm(forms.ModelForm):
    class Meta:
        model = WorkerAvailability
        fields = ['available_date', 'start_time', 'end_time']

        widgets = {
            'available_date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'start_time': forms.TimeInput(attrs={'type': 'time', 'class': 'form-control'}),
            'end_time': forms.TimeInput(attrs={'type': 'time', 'class': 'form-control'}),
        }


# ==============================
# WORKER EARNING FORM (RARELY USED)
# ==============================
class WorkerEarningForm(forms.ModelForm):
    class Meta:
        model = WorkerEarning
        fields = ['total_earning', 'monthly_earning']

        widgets = {
            'total_earning': forms.NumberInput(attrs={'class': 'form-control'}),
            'monthly_earning': forms.NumberInput(attrs={'class': 'form-control'}),
        }