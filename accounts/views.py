
from django.shortcuts import render, redirect
from .forms import RegisterForm, ProfileForm
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth import update_session_auth_hash
from django.contrib.auth.forms import PasswordChangeForm
from django.utils import timezone
from django.contrib import messages
from django.contrib.auth.forms import UserChangeForm
from django.shortcuts import render, redirect, get_object_or_404
from django.core.paginator import Paginator
def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, 'Your account has been created successfully! Please log in.')
            return redirect('login')
    else:
        form = RegisterForm()

    return render(
        request,
        'accounts/register.html',
        {'form': form}
    )


def user_login(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)

        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f"Welcome back, {user.username}!")
            return redirect('dashboard')
    else:
        form = AuthenticationForm()

    return render(request, 'accounts/login.html', {'form': form})


def user_logout(request):
    messages.success(request, 'You have been logged out successfully!')
    logout(request)
    return redirect('login')


@login_required
def dashboard(request):
    from tasks.models import Task

    user_tasks = Task.objects.filter(user=request.user)
    
    # Task statistics
    total_tasks = user_tasks.count()

    completed_tasks = user_tasks.filter(
        status='Completed'
    ).count()

    pending_tasks = user_tasks.filter(
        status='Pending'
    ).count()

    in_progress_tasks = user_tasks.filter(
        status='In Progress'
    ).count()

    # Completion percentage
    if total_tasks > 0:
        progress = round((completed_tasks / total_tasks) * 100, 1)
    else:
        progress = 0

    # Get five most recently created tasks
    recent_tasks = user_tasks.order_by('-created_at')[:5]

    context = {
    'total_tasks': total_tasks,
    'completed_tasks': completed_tasks,
    'pending_tasks': pending_tasks,
    'in_progress_tasks': in_progress_tasks,
    'progress': progress,
    'recent_tasks': recent_tasks,
    'today': timezone.localdate(),
}

    return render(
        request,
        'accounts/dashboard.html',
        context
    )

@login_required
def profile(request):
    if request.method == 'POST':
        form = ProfileForm(request.POST, instance=request.user)

        if form.is_valid():
            form.save()
            messages.success(request, 'Profile updated successfully!')
            return redirect('profile')
    else:
        form = ProfileForm(instance=request.user)

    return render(request, 'accounts/profile.html', {
        'form': form
    })
@login_required
def change_password(request):
    if request.method == 'POST':
        form = PasswordChangeForm(
            user=request.user,
            data=request.POST
        )

        if form.is_valid():
            user = form.save()
            update_session_auth_hash(request, user)

            messages.success(
                request,
                'Your password has been changed successfully!'
            )
            return redirect('profile')
    else:
        form = PasswordChangeForm(user=request.user)

    return render(request, 'accounts/change_password.html', {
        'form': form
    })