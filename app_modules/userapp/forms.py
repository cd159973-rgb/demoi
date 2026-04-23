from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import CustomUser


class RegisterForm(UserCreationForm):
    class Meta:
        model = CustomUser
        fields = [
            'username', 'email', 'phone',
            'address', 'city', 'state', 'pincode',
            'role', 
            'password1', 'password2'
        ]

    def save(self, commit=True):
        user = super().save(commit=False)

        user.is_verified = True

        if user.role == 'WORKER':
            user.is_approved = False
        else:
            user.is_approved = True

        if commit:
            user.save()
        return user