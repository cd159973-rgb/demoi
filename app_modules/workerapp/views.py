from django.shortcuts import redirect, render, get_object_or_404
from app_modules.adminapp.models import Booking
from django.contrib.auth.decorators import login_required
from app_modules.workerapp.models import WorkerSkill, WorkerProfile
from app_modules.adminapp.models import Service


# Create your views here.

def worker_dashboard(request):
    return render(request,'workerapp/worker_dashboard.html')

def availability(request):
    return render(request,'workerapp/availability.html')

def earnings(request):
    return render(request,'workerapp/earnings.html')

def feedback(request):
    return render(request,'workerapp/feedback.html')

def job_detail(request):
    return render(request,'workerapp/job_detail.html')

@login_required
def jobs(request):
    worker = request.user

    # Get services this worker can do
    worker_services = WorkerSkill.objects.all()

    # Filter bookings based on worker skills
    bookings = Booking.objects.all()

    return render(request, 'workerapp/jobs.html', {
        'bookings': bookings,
        'worker_services': worker_services
    })

@login_required
def accept_job(request, booking_id):
    booking = get_object_or_404(Booking, id=booking_id)

    booking.worker = request.user
    booking.status = 'Assigned'
    booking.save()

    return redirect('jobs')


@login_required
def reject_job(request, booking_id):
    booking = get_object_or_404(Booking, id=booking_id)

    booking.status = 'Cancelled'
    booking.save()

    return redirect('jobs')

def skills(request):
    return render(request,'workerapp/skills.html')


@login_required
def worker_profile(request):
    worker = request.user

    # Create profile safely (fix NOT NULL error)
    profile, created = WorkerProfile.objects.get_or_create(
        user=worker,
        defaults={
            'experience_years': 0,
            'bio': '',
            'service_area': ''
        }
    )

    services = Service.objects.all()

    # ✅ Get selected skill IDs
    worker_skills = WorkerSkill.objects.filter(
        worker=worker
    ).values_list('service_id', flat=True)

    # 🔥 HANDLE FORM SUBMIT
    if request.method == "POST":
        profile.experience_years = request.POST.get('experience')
        profile.bio = request.POST.get('bio')
        profile.service_area = request.POST.get('area')
        profile.save()

        # Save skills
        selected_skills = request.POST.getlist('skills')

        # delete old skills
        WorkerSkill.objects.filter(worker=worker).delete()

        # add new skills
        for skill_id in selected_skills:
            WorkerSkill.objects.create(
                worker=worker,
                service_id=skill_id,
                skill_level="Intermediate"
            )

        return redirect('worker_profile')

    return render(request, 'workerapp/worker_profile.html', {
        'profile': profile,
        'services': services,
        'worker_skills': worker_skills   # ✅ IMPORTANT
    })