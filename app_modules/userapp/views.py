from urllib import request

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth import get_user_model
from django.contrib.auth.decorators import login_required
from datetime import datetime
from .models import ContactMessage
from app_modules.adminapp.models import Service,ServiceCategory
from app_modules.adminapp.models import Booking
from .models import CustomUser, JobApplication, WorkerApplication,Review
from django.db.models import Avg

User = get_user_model()

# Create your views here.
def index(request):
    services = Service.objects.filter(is_active=True)[:8]
    reviews = Review.objects.order_by('-id')[:6]

    total_workers = CustomUser.objects.filter(role='WORKER', is_approved=True).count()
    total_users = CustomUser.objects.filter(role='USER').count()
    total_bookings = Booking.objects.count()
    completed_jobs = Booking.objects.filter(status="Completed").count()

    avg_rating = Review.objects.aggregate(avg=Avg('rating'))['avg'] or 0

    context = {
        "services": services,
        "reviews": reviews,
        "total_workers": total_workers,
        "total_users": total_users,
        "total_bookings": total_bookings,
        "completed_jobs": completed_jobs,
        "avg_rating": round(avg_rating, 1),
    }

    return render(request, 'userapp/index.html', context)

def about(request):
    return render(request,'userapp/about.html')

def blog_detail(request):
    return render(request,'userapp/blog_detail.html')

def blog(request):
    return render(request,'userapp/blog.html')

@login_required
def booking(request, service_id):
    service = get_object_or_404(Service, id=service_id, is_active=True)

    if request.method == "POST":
        booking_date = request.POST.get("date")
        booking_time = request.POST.get("time")
        address = request.POST.get("address")
        city = request.POST.get("city")

        # 🔥 Dynamic pricing logic
        price = service.base_price

        if booking_time == "13:00":
            price += 50
        elif booking_time == "16:00":
            price += 100
        elif booking_time == "19:00":
            price += 150

        # 🔥 Assign worker
        worker = User.objects.filter(
            role='WORKER',
            is_approved=True,
            city__iexact=city   # ✅ same city
        ).first()

        if not worker:
            # fallback → any worker
            worker = User.objects.filter(
                role='WORKER',
                is_approved=True
            ).first()

        booking = Booking.objects.create(
            user=request.user,
            service=service,
            worker=worker,
            booking_date=booking_date,
            booking_time=booking_time,
            address=address,
            total_price=price
        )

        return redirect("booking_success", booking_id=booking.id)

    return render(request, "userapp/booking.html", {"service": service})

@login_required
def booking_success(request, booking_id):
    booking = get_object_or_404(Booking, id=booking_id)

    return render(request, "userapp/booking_success.html", {
        "booking": booking
    })

def career(request):
    return render(request,'userapp/career.html')

@login_required
def add_review(request, booking_id):
    booking = get_object_or_404(Booking, id=booking_id)

    # ✅ prevent duplicate review (better check with user also)
    if Review.objects.filter(booking=booking, user=request.user).exists():
        return redirect('index')

    if request.method == "POST":
        rating = request.POST.get("rating")
        review_text = request.POST.get("review_text")

        Review.objects.create(
            booking=booking,
            user=request.user,
            worker=booking.worker,
            rating=rating,
            review_text=review_text
        )

        return redirect('index')

    # ✅ THIS LINE WAS MISSING
    return render(request, 'userapp/add_review.html', {
        'booking': booking
    })

@login_required(login_url='login')
def apply_job(request):
    if request.method == "POST":
        JobApplication.objects.create(
            user=request.user,
            job_title=request.POST.get('job_title'),
            resume=request.FILES.get('resume'),
            cover_letter=request.POST.get('cover_letter')
        )
        return redirect('apply_success')

    return render(request, 'userapp/apply_job.html')


@login_required(login_url='login')
def join_worker(request):
    if request.method == "POST":
        WorkerApplication.objects.create(
            user=request.user,
            skills=request.POST.get('skills'),
            experience=request.POST.get('experience'),
            document=request.FILES.get('document')
        )
        return redirect('join_success')

    return render(request, 'userapp/join_worker.html')

def apply_success(request):
    return render(request, 'userapp/apply_success.html')


def join_success(request):
    return render(request, 'userapp/join_success.html')


def contact(request):
    if request.method == "POST":
        ContactMessage.objects.create(
            name=request.POST.get('name'),
            phone=request.POST.get('phone'),
            email=request.POST.get('email'),
            subject=request.POST.get('subject'),
            message=request.POST.get('message')
        )
        return redirect('contact')   # reload page after submit

    return render(request, 'userapp/contact.html')


@login_required
def my_bookings(request):
    bookings = Booking.objects.filter(user=request.user).order_by('-id')

    context = {
        'bookings': bookings,
        'total': bookings.count(),
        'pending': bookings.filter(status="Pending").count(),
        'completed': bookings.filter(status="Completed").count(),
        'cancelled': bookings.filter(status="Cancelled").count(),
    }
    return render(request, 'userapp/my_bookings.html', context)

from django.contrib import messages

@login_required(login_url='login')
def profile(request):
    user = request.user

    if request.method == "POST":
        user.first_name = request.POST.get('first_name')
        user.last_name = request.POST.get('last_name')
        user.email = request.POST.get('email')
        user.phone = request.POST.get('phone')
        user.city = request.POST.get('city')
        user.pincode = request.POST.get('pincode')

        user.save()

        messages.success(request, "Profile updated successfully!")
        return redirect('profile')

    return render(request, 'userapp/profile.html')

def services(request):
    services = Service.objects.all()
    categories = ServiceCategory.objects.all()

    return render(request, "userapp/services.html", {
        "services": services,
        "categories": categories
    })

# ------------------------------------------------------login, register, logout----------------------------------------------------------

def login_user(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is None:
            messages.error(request, "Invalid username or password")
            return redirect('login')

        if user.role == 'WORKER' and not user.is_approved:
            messages.error(request, "Your account is waiting for admin approval.")
            return redirect('login')

        login(request, user)
        messages.success(request, f"Welcome {user.username}!")

        if user.role == 'ADMIN':
            return redirect('dashboard')

        elif user.role == 'WORKER':
            return redirect('worker_dashboard')

        elif user.role == 'USER':
            return redirect('index')

    return render(request, 'userapp/login.html')


def register(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')
        role = request.POST.get('role', 'USER').upper()

        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')

        profile_image = request.FILES.get('profile_image')
        city = request.POST.get('city')
        pincode = request.POST.get('pincode')

        if password != confirm_password:
            messages.error(request, "Passwords do not match!")
            return redirect('register')

        if CustomUser.objects.filter(username=username).exists():
            messages.error(request, "Username already exists!")
            return redirect('register')

        if CustomUser.objects.filter(email=email).exists():
            messages.error(request, "Email already registered!")
            return redirect('register')

        if role not in ['USER', 'WORKER']:
            role = 'USER'

        is_approved = False if role == 'WORKER' else True

        user = CustomUser.objects.create_user(
            username=username,
            email=email,
            phone=phone,
            password=password,
            role=role,
            first_name=first_name,
            last_name=last_name,
            profile_image=profile_image,
            city=city,
            pincode=pincode,
            is_verified=True,
            is_approved=is_approved
        )

        if role == 'WORKER':
            messages.success(request, "Registered! Wait for admin approval.")
        else:
            messages.success(request, "Registered successfully! Please login.")

        return redirect('login')

    return render(request, 'userapp/register.html')


def logout_user(request):
    logout(request)
    return redirect('login')





