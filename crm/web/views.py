from django.shortcuts import redirect, render
from django.http import HttpResponse
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages

from .models import Customer

# Create your views here.

def home(request):
    if not request.user.is_authenticated:
        return redirect('login')
    return render(request, 'home.html')

def login_view(request):
    if request.user.is_authenticated:
        return redirect('home')
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            messages.error(request, "Invalid credentials")
    return render(request, 'login.html')

def logout_view(request):
    logout(request)
    return redirect('login')

def signup_view(request):
    if request.user.is_authenticated:
        return redirect('home')
    if request.method == 'POST':
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']
        password_confirm = request.POST['password_confirm']
        
        if password != password_confirm:
            messages.error(request, "Passwords do not match")
            return render(request, 'signup.html')
        
        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return render(request, 'signup.html')
        
        user = User.objects.create_user(username=username, email=email, password=password)
        messages.success(request, "Account created successfully. Please login.")
        return redirect('login')
    return render(request, 'signup.html')

def dashboard_view(request):
    if not request.user.is_authenticated:
        return redirect('login')
    if request.user.is_superuser:
        customers = Customer.objects.all()
    else:
        customers = request.user.customer_set.all()
    return render(request, 'dashboard.html', {'customers': customers})

def add_customer(request):
    if not request.user.is_authenticated:
        return redirect('login')
    
    if request.method == 'POST':
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        email = request.POST.get('email')
        phone = request.POST.get('phone', '')
        address = request.POST.get('address', '')
        city = request.POST.get('city', '')
        state = request.POST.get('state', '')
        zip_code = request.POST.get('zip_code', '')
        
        try:
            Customer.objects.create(
                first_name=first_name,
                last_name=last_name,
                email=email,
                phone=phone,
                address=address,
                city=city,
                state=state,
                zip_code=zip_code,
                user=request.user
            )
            messages.success(request, "Customer added successfully!")
        except Exception as e:
            messages.error(request, f"Error adding customer: {str(e)}")
        
        return redirect('dashboard')
    
    return redirect('dashboard')

def delete_customer(request, customer_id):
    if not request.user.is_authenticated:
        return redirect('login')
    try:
        customer = Customer.objects.get(id=customer_id, user=request.user)
        customer.delete()
        messages.success(request, "Customer deleted successfully!")
        return redirect('dashboard')
    except Customer.DoesNotExist:
        messages.error(request, "Customer not found or you don't have permission to delete it.")
    except Exception as e:
        messages.error(request, f"Error deleting customer: {str(e)}")
        
def update_customer(request, customer_id):
    if not request.user.is_authenticated:
        return redirect('login')
    try:
        customer = Customer.objects.get(id=customer_id, user=request.user)
        if request.method == 'POST':
            customer.first_name = request.POST.get('first_name', customer.first_name)
            customer.last_name = request.POST.get('last_name', customer.last_name)
            customer.email = request.POST.get('email', customer.email)
            customer.phone = request.POST.get('phone', customer.phone)
            customer.address = request.POST.get('address', customer.address)
            customer.city = request.POST.get('city', customer.city)
            customer.state = request.POST.get('state', customer.state)
            customer.zip_code = request.POST.get('zip_code', customer.zip_code)
            customer.save()
            messages.success(request, "Customer updated successfully!")
            return redirect('dashboard')
        return render(request, 'update_customer.html', {'customer': customer})
    except Customer.DoesNotExist:
        messages.error(request, "Customer not found or you don't have permission to update it.")
    except Exception as e:
        messages.error(request, f"Error updating customer: {str(e)}")
    return redirect('dashboard')


def profile_view(request):
    if not request.user.is_authenticated:
        return redirect('login')
    return render(request, 'profile.html')