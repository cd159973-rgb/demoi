from django.urls import path,include
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('error_404/', views.error_404, name='404-error'),
    path('add_service/', views.Add_Service, name='add-service'),
    path('create_invoice/', views.Create_Invoice, name='create-invoice'),
    path('invoice_details/', views.Invoice_details, name='invoice-detail'),
    path('payment/', views.Payment, name='payment'),
    path('service/', views.Services, name='service'),
    path('category/', views.category_list, name='category_list'),
    path('add_category/', views.add_category, name='add_category'),
    path('user_detail/', views.User_Detail, name='user-detail'),
    path('user/', views.User, name='user'),
]