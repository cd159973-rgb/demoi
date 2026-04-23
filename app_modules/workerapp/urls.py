from django.urls import path,include
from . import views

urlpatterns = [
    path('',views.worker_dashboard,name='worker_dashboard'),
    path('availability/',views.availability,name='availability'),
    path('earnings/',views.earnings,name='earnings'),
    path('feedback/',views.feedback,name='feedback'),
    path('job_detail/',views.job_detail,name='job_detail'),
    path('jobs/',views.jobs,name='jobs'),
    path('accept/<int:booking_id>/', views.accept_job, name='accept_job'),
    path('reject/<int:booking_id>/', views.reject_job, name='reject_job'),
    path('skills/',views.skills,name='skills'),
    path('worker_profile/',views.worker_profile,name='worker_profile'),
]