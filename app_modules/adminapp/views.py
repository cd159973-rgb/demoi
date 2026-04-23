from urllib import request

from django.shortcuts import redirect, render , get_object_or_404
from app_modules.userapp.models import CustomUser
from.models import Service, ServiceCategory
from django.contrib import messages

# Create your views here.

def dashboard(request):
    return render(request,"adminapp/dashboard.html")

def error_404(request):
    return render(request,"adminapp/404-error.html")

def category_list(request):
    categories = ServiceCategory.objects.all()
    return render(request, 'adminapp/category_list.html', {'categories': categories})


def add_category(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        ServiceCategory.objects.create(name=name)
        return redirect('category_list')

    return render(request, 'adminapp/add_category.html')


def Add_Service(request):
    categories = ServiceCategory.objects.all()

    if request.method == "POST":
        name = request.POST.get('name')
        category_id = request.POST.get('category')
        price = request.POST.get('price')
        time = request.POST.get('time')
        description = request.POST.get('description')
        is_active = request.POST.get('is_active') == 'True'

        category = ServiceCategory.objects.get(id=category_id)

        # ✅ Save to DB
        Service.objects.create(
            name=name,
            category=category,
            base_price=price,
            estimated_time=time,
            description=description,
            is_active=is_active
        )

        messages.success(request, "Service added successfully!")

        # ✅ Redirect to service page
        return redirect('service')

    return render(request, 'adminapp/add-service.html', {
        'categories': categories
    })

def Create_Invoice(request):
    return render(request,"adminapp/create-invoice.html")

def Invoice_details(request):
    return render(request,"adminapp/invoice-detail.html")

def Payment(request):
    return render(request,"adminapp/payment.html")


def Services(request):
    services = Service.objects.prefetch_related('subservices').all()

        # TOGGLE ACTIVE / INACTIVE
    if request.GET.get('toggle_id'):
        service = get_object_or_404(Service, id=request.GET.get('toggle_id'))
    
        service.is_active = not service.is_active  # toggle
        service.save()

        return redirect('service')

    view_service = None
    edit_service = None

    # VIEW
    if request.GET.get('view_id'):
        view_service = get_object_or_404(Service, id=request.GET.get('view_id'))

    # EDIT
    if request.method == "POST":
        service_id = request.POST.get('service_id')
        service = get_object_or_404(Service, id=service_id)

        service.name = request.POST.get('name')
        service.base_price = request.POST.get('price')
        service.estimated_time = request.POST.get('time')
        service.save()

        return redirect('service')

    # DELETE
    if request.GET.get('delete_id'):
        service = get_object_or_404(Service, id=request.GET.get('delete_id'))
        service.delete()
        return redirect('service')

    return render(request, "adminapp/service.html", {
        'services': services,
        'view_service': view_service,
        'edit_service': edit_service
    })



def User_Detail(request):
    role = request.GET.get('role')  # ?role=user or worker

    if role == 'worker':
        users = CustomUser.objects.filter(role='WORKER')
    elif role == 'user':
        users = CustomUser.objects.filter(role='USER')
    else:
        users = CustomUser.objects.all()

    user_id = request.GET.get('user_id')

    if user_id:
        selected_user = get_object_or_404(CustomUser, id=user_id)
    else:
        selected_user = users.first()

    return render(request, 'adminapp/user-detail.html', {
        'users': users,
        'selected_user': selected_user,
        'current_role': role
    })

def User(request):
    return render(request,"adminapp/user.html")