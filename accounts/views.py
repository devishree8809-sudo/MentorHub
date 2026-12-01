
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User

from .models import UserProfile
from projects.models import Project, Checkpoint
from reviews.models import Review


def login_view(request):

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            return redirect('dashboard')

        messages.error(request, 'Invalid username or password')

    return render(request, 'accounts/login.html')

@login_required
def dashboard(request):

    # Superuser goes to Custom Admin Dashboard
    if request.user.is_superuser:
        return redirect('custom_admin_dashboard')

    profile = getattr(request.user, 'userprofile', None)

    if profile:
        role = profile.role
    else:
        return render(request, 'accounts/no_role.html')

    dashboard_templates = {
        'student': 'accounts/student_dashboard.html',
        'mentor': 'accounts/mentor_dashboard.html',
        'coordinator': 'accounts/coordinator_dashboard.html',
    }

    template = dashboard_templates.get(role)

    if template is None:
        return render(request, 'accounts/no_role.html')

    return render(request, template, {
        'user': request.user,
        'role': role,
    })



@login_required
def custom_admin_dashboard(request):

    # Only superuser can access this dashboard
    if not request.user.is_superuser:
        messages.error(
            request,
            'You are not authorized to access the Admin Dashboard.'
        )
        return redirect('dashboard')

    context = {
        'total_users': User.objects.count(),

        'total_students': UserProfile.objects.filter(
            role='student'
        ).count(),

        'total_mentors': UserProfile.objects.filter(
            role='mentor'
        ).count(),

        'total_coordinators': UserProfile.objects.filter(
            role='coordinator'
        ).count(),

        'total_projects': Project.objects.count(),

        'pending_projects': Project.objects.filter(
            status='pending'
        ).count(),

        'completed_projects': Project.objects.filter(
            status='completed'
        ).count(),

        'total_checkpoints': Checkpoint.objects.count(),

        'submitted_checkpoints': Checkpoint.objects.filter(
            status='submitted'
        ).count(),

        'approved_checkpoints': Checkpoint.objects.filter(
            status='approved'
        ).count(),

        'total_reviews': Review.objects.count(),
    }

    return render(
        request,
        'accounts/custom_admin_dashboard.html',
        context
    )


def logout_view(request):
    logout(request)
    return redirect('login')
