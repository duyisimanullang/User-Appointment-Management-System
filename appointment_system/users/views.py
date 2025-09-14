from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from .forms import LoginForm, RegisterForm
from django.http import JsonResponse
from .models import User

@login_required
def user_profile_api(request, user_id=None):
    if user_id:
        user = User.objects.get(id=user_id)
    else:
        user = request.user
    
    data = {
        'id': user.id,
        'username': user.username,
        'name': user.get_full_name(),
        'preferred_timezone': user.preferred_timezone,
    }
    
    return JsonResponse(data)

def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            user.name = form.cleaned_data.get('name')
            user.preferred_timezone = form.cleaned_data.get('preferred_timezone')
            user.save()
            user.backend = 'users.backends.UsernameBackend'
            login(request, user)
            return redirect('appointments:appointment_list')
    else:
        form = RegisterForm()

    return render(request, 'users/register.html', {'form': form})

def login_view(request):
    error_message = None
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            user, created = User.objects.get_or_create(username=username, defaults={'preferred_timezone': 'UTC'})
            user.backend = 'users.backends.UsernameBackend'
            login(request, user)
            return redirect('appointments:appointment_list')
        else:
            error_message = "Invalid username. Please register if you don't have an account."
    else:
        form = LoginForm()
    
    return render(request, 'users/login.html', {'form': form, 'error_message': error_message})

@login_required
def logout_view(request):
    logout(request)
    return redirect('users:login')

@login_required
def profile_view(request):
    from .forms import UserProfileForm
    if request.method == 'POST':
        form = UserProfileForm(request.POST, instance=request.user)
        if form.is_valid():
            form.save()
            return redirect('users:profile')
    else:
        form = UserProfileForm(instance=request.user)
    return render(request, 'users/profile.html', {'form': form})
