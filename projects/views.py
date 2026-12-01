
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from .forms import ProjectForm
from .models import Project, Checkpoint
from django.utils import timezone
from .forms import ProjectForm, ProjectAssignmentForm


@login_required
def create_project(request):
    profile = getattr(request.user, 'userprofile', None)

    if not profile or profile.role != 'coordinator':
        messages.error(
            request,
            'Only coordinators can assign projects.'
        )
        return redirect('dashboard')

    return redirect('assign_project')




@login_required
def my_projects(request):
    projects = Project.objects.filter(
        student=request.user
    ).prefetch_related(
        'reviews',
        'checkpoints'
    ).order_by('-created_at')

    for project in projects:
        checkpoints = list(project.checkpoints.all())

        total = len(checkpoints)

        approved = sum(
            checkpoint.status == 'approved'
            for checkpoint in checkpoints
        )

        project.checkpoint_total = total
        project.approved_count = approved

        project.progress_percent = (
            round((approved / total) * 100)
            if total > 0 else 0
        )

    return render(request, 'projects/my_projects.html', {
        'projects': projects
    })


@login_required
def assign_project(request):
    profile = getattr(request.user, 'userprofile', None)

    if not profile or profile.role != 'coordinator':
        messages.error(
            request,
            'Only coordinators can assign projects.'
        )
        return redirect('dashboard')

    if request.method == 'POST':
        form = ProjectAssignmentForm(request.POST)

        if form.is_valid():
            project = form.save(commit=False)
            project.assigned_by = request.user
            project.save()

            checkpoint_names = [
                'proposal',
                'design',
                'core_build',
                'live_demo',
                'hidden_challenge',
                'defense',
            ]

            for checkpoint_name in checkpoint_names:
                Checkpoint.objects.get_or_create(
                    project=project,
                    name=checkpoint_name
                )

            messages.success(
                request,
                f'Project successfully assigned to {project.student.username}!'
            )

            return redirect('coordinator_dashboard')

    else:
        form = ProjectAssignmentForm()

    return render(request, 'projects/assign_project.html', {
        'form': form
    })


@login_required
def coordinator_dashboard(request):
    profile = getattr(request.user, 'userprofile', None)

    if not profile or profile.role != 'coordinator':
        messages.error(
            request,
            'Only coordinators can access this page.'
        )
        return redirect('dashboard')

    projects = Project.objects.all().select_related(
        'student'
    ).prefetch_related(
        'reviews',
        'checkpoints'
    ).order_by('-created_at')

    # Project statistics
    total_projects = projects.count()
    completed_projects = projects.filter(status='completed').count()
    pending_projects = projects.filter(status='pending').count()
    rejected_projects = projects.filter(status='rejected').count()

    # Checkpoint statistics
    total_checkpoints = Checkpoint.objects.count()

    submitted_checkpoints = Checkpoint.objects.filter(
        status='submitted'
    ).count()

    approved_checkpoints = Checkpoint.objects.filter(
        status='approved'
    ).count()

    pending_checkpoints = Checkpoint.objects.filter(
        status='pending'
    ).count()

    needs_changes_checkpoints = Checkpoint.objects.filter(
        status='needs_changes'
    ).count()

    rejected_checkpoints = Checkpoint.objects.filter(
        status='rejected'
    ).count()

    return render(request, 'projects/coordinator_dashboard.html', {
        'projects': projects,

        'total_projects': total_projects,
        'completed_projects': completed_projects,
        'pending_projects': pending_projects,
        'rejected_projects': rejected_projects,

        'total_checkpoints': total_checkpoints,
        'submitted_checkpoints': submitted_checkpoints,
        'approved_checkpoints': approved_checkpoints,
        'pending_checkpoints': pending_checkpoints,
        'needs_changes_checkpoints': needs_changes_checkpoints,
        'rejected_checkpoints': rejected_checkpoints,
    })
@login_required
def submit_checkpoint(request, checkpoint_id):
    checkpoint = get_object_or_404(
        Checkpoint,
        id=checkpoint_id,
        project__student=request.user
    )

    if request.method == 'POST':
        submission = request.POST.get('student_submission', '').strip()

        if submission:
            checkpoint.student_submission = submission
            checkpoint.status = 'submitted'
            checkpoint.submitted_at = timezone.now()
            checkpoint.save()

            messages.success(
                request,
                'Checkpoint submitted successfully!'
            )

            return redirect('my_projects')

    return render(request, 'projects/submit_checkpoint.html', {
        'checkpoint': checkpoint
    })