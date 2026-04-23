from django.urls import path,include
from . import views

urlpatterns = [
    path('',views.index,name='index'),
    path('about/',views.about,name='about'),
    path('blog_detail/',views.blog_detail,name='blog_detail'),
    path('blog/',views.blog,name='blog'),
    path('booking/<int:service_id>/',views.booking,name='booking'),
    path('booking/success/<int:booking_id>/', views.booking_success, name='booking_success'),
    path('add-review/<int:booking_id>/', views.add_review, name='add_review'),
    path('career/',views.career,name='career'),
    path('apply-job/', views.apply_job, name='apply_job'),
    path('join-worker/', views.join_worker, name='join_worker'),
    path('apply-success/', views.apply_success, name='apply_success'),
    path('join-success/', views.join_success, name='join_success'),
    path('contact/',views.contact,name='contact'),
    path('my_bookings/',views.my_bookings,name='my_bookings'),
    path('profile/',views.profile,name='profile'),
    path('services/',views.services,name='services'),

# ---------------------------------------login, register, logout-----------------------------------------------------------------------------------
    path('login_user/',views.login_user,name='login'),
    path('register/',views.register,name='register'),
    path('logout/',views.logout_user,name='logout'),
]