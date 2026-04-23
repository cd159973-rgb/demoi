from django import forms
from .models import ServiceCategory, Service, Booking, Invoice, Payment


# ==============================
# SERVICE CATEGORY FORM
# ==============================
class ServiceCategoryForm(forms.ModelForm):
    class Meta:
        model = ServiceCategory
        fields = ['name', 'description', 'icon']

        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control'}),
        }


# ==============================
# SERVICE FORM
# ==============================
class ServiceForm(forms.ModelForm):
    class Meta:
        model = Service
        fields = ['category', 'name', 'description', 'base_price', 'estimated_time', 'is_active']

        widgets = {
            'category': forms.Select(attrs={'class': 'form-control'}),
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control'}),
            'base_price': forms.NumberInput(attrs={'class': 'form-control'}),
            'estimated_time': forms.NumberInput(attrs={'class': 'form-control'}),
        }


# ==============================
# BOOKING FORM
# ==============================
class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = [
            'service',
            'booking_date',
            'booking_time',
            'address',
            'latitude',
            'longitude'
        ]

        widgets = {
            'service': forms.Select(attrs={'class': 'form-control'}),
            'booking_date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'booking_time': forms.TimeInput(attrs={'type': 'time', 'class': 'form-control'}),
            'address': forms.Textarea(attrs={'class': 'form-control'}),
        }


# ==============================
# INVOICE FORM
# ==============================
class InvoiceForm(forms.ModelForm):
    class Meta:
        model = Invoice
        fields = ['booking', 'invoice_number', 'service_charge', 'tax_amount', 'total_amount']

        widgets = {
            'booking': forms.Select(attrs={'class': 'form-control'}),
            'invoice_number': forms.TextInput(attrs={'class': 'form-control'}),
            'service_charge': forms.NumberInput(attrs={'class': 'form-control'}),
            'tax_amount': forms.NumberInput(attrs={'class': 'form-control'}),
            'total_amount': forms.NumberInput(attrs={'class': 'form-control'}),
        }


# ==============================
# PAYMENT FORM
# ==============================
class PaymentForm(forms.ModelForm):
    class Meta:
        model = Payment
        fields = ['invoice', 'payment_method', 'payment_status', 'transaction_id']

        widgets = {
            'invoice': forms.Select(attrs={'class': 'form-control'}),
            'payment_method': forms.TextInput(attrs={'class': 'form-control'}),
            'payment_status': forms.TextInput(attrs={'class': 'form-control'}),
            'transaction_id': forms.TextInput(attrs={'class': 'form-control'}),
        }