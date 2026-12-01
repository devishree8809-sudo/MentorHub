
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from .models import Review
from .forms import ReviewForm
from projects.models import Project, Checkpoint
from django.utils import timezone

@login_required
def mentor_projects(request):
    profile = getattr(request.user, 'userprofile', None)

    if not profile or profile.role != 'mentor':
        messages.error(request, 'Only mentors can access this page.')
        return redirect('dashboard')

    projects = Project.objects.all().order_by('-created_at')

    submitted_checkpoints = Checkpoint.objects.filter(
        status='submitted'
    ).select_related(
        'project',
        'project__student'
    ).order_by('-submitted_at')

    return render(request, 'reviews/mentor_projects.html', {
        'projects': projects,
        'submitted_checkpoints': submitted_checkpoints
    })


@login_required
def add_review(request, project_id):
    profile = getattr(request.user, 'userprofile', None)

    if not profile or profile.role != 'mentor':
        messages.error(request, 'Only mentors can review projects.')
        return redirect('dashboard')

    project = get_object_or_404(Project, id=project_id)

    existing_review = Review.objects.filter(
        project=project,
        mentor=request.user
    ).first()

    if request.method == 'POST':
        form = ReviewForm(request.POST)

        if form.is_valid():
            if existing_review:
                review = existing_review
                review.comments = form.cleaned_data['comments']
                review.status = form.cleaned_data['status']
            else:
                review = form.save(commit=False)
                review.project = project
                review.mentor = request.user

            review.save()

            if review.status == 'approved':
                project.status = 'completed'
            elif review.status == 'rejected':
                project.status = 'rejected'
            elif review.status == 'needs_changes':
                project.status = 'in_progress'
            else:
                project.status = 'pending'

            project.save()

            messages.success(request, 'Review submitted successfully!')
            return redirect('mentor_projects')

    else:
        if existing_review:
            form = ReviewForm(instance=existing_review)
        else:
            form = ReviewForm()

    return render(request, 'reviews/add_review.html', {
        'form': form,
        'project': project
    })
@login_required
def coordinator_dashboard(request):
    profile = getattr(request.user, 'userprofile', None)

    if not profile or profile.role != 'coordinator':
        messages.error(request, 'Only coordinators can access this page.')
        return redirect('dashboard')

    projects = Project.objects.all().select_related(
        'student'
    ).prefetch_related(
        'reviews'
    ).order_by('-created_at')

    return render(request, 'projects/coordinator_dashboard.html', {
        'projects': projects
    })
@login_required
def review_checkpoint(request, checkpoint_id):
    profile = getattr(request.user, 'userprofile', None)

    if not profile or profile.role != 'mentor':
        messages.error(request, 'Only mentors can review checkpoints.')
        return redirect('dashboard')

    checkpoint = get_object_or_404(
        Checkpoint,
        id=checkpoint_id,
        status='submitted'
    )

    if request.method == 'POST':
        status = request.POST.get('status')
        feedback = request.POST.get('mentor_feedback', '').strip()

        allowed_statuses = [
            'approved',
            'rejected',
            'needs_changes'
        ]

        if status not in allowed_statuses:
            messages.error(request, 'Invalid review status.')
        else:
            checkpoint.mentor = request.user
            checkpoint.mentor_feedback = feedback
            checkpoint.status = status
            checkpoint.reviewed_at = timezone.now()
            checkpoint.save()

            messages.success(
                request,
                'Checkpoint reviewed successfully!'
            )
            return redirect('mentor_projects')

    return render(request, 'reviews/review_checkpoint.html', {
        'checkpoint': checkpoint
    })    