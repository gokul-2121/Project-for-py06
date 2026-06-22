from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.utils import timezone
from .models import CareerPath, Milestone, UserProgress


def career_paths(request):
    """List all available career paths."""
    paths = CareerPath.objects.all()

    # If user is logged in, show their progress
    user_progress = {}
    if request.user.is_authenticated:
        for path in paths:
            milestones = path.milestones.count()
            completed = UserProgress.objects.filter(
                user=request.user,
                milestone__career_path=path,
                completed=True
            ).count()
            user_progress[path.id] = {
                'total': milestones,
                'completed': completed,
                'percentage': round((completed / milestones) * 100) if milestones > 0 else 0,
            }

    return render(request, 'roadmap/career_paths.html', {
        'paths': paths,
        'user_progress': user_progress,
    })


@login_required
def roadmap_view(request, path_id):
    """Display a career path roadmap with milestones and user progress."""
    career_path = get_object_or_404(CareerPath, id=path_id)
    milestones = career_path.milestones.all()

    # Get or create progress entries for each milestone
    milestone_data = []
    completed_count = 0

    for milestone in milestones:
        progress, created = UserProgress.objects.get_or_create(
            user=request.user,
            milestone=milestone,
            defaults={'completed': False}
        )
        milestone_data.append({
            'milestone': milestone,
            'progress': progress,
            'resources': milestone.get_resources_list(),
        })
        if progress.completed:
            completed_count += 1

    total = milestones.count()
    percentage = round((completed_count / total) * 100) if total > 0 else 0

    return render(request, 'roadmap/roadmap.html', {
        'career_path': career_path,
        'milestone_data': milestone_data,
        'completed_count': completed_count,
        'total_milestones': total,
        'percentage': percentage,
    })


@login_required
def toggle_milestone(request, milestone_id):
    """Toggle a milestone's completion status (AJAX)."""
    if request.method != 'POST':
        return JsonResponse({'status': 'error', 'message': 'POST required'}, status=405)

    milestone = get_object_or_404(Milestone, id=milestone_id)
    progress, created = UserProgress.objects.get_or_create(
        user=request.user,
        milestone=milestone,
        defaults={'completed': False}
    )

    # Toggle completion
    progress.completed = not progress.completed
    progress.completed_at = timezone.now() if progress.completed else None
    progress.save()

    return JsonResponse({
        'status': 'ok',
        'completed': progress.completed,
    })


@login_required
def progress_dashboard(request):
    """User's overall progress dashboard across all career paths."""
    paths = CareerPath.objects.all()
    path_progress = []
    total_milestones = 0
    total_completed = 0

    for path in paths:
        milestones = path.milestones.count()
        completed = UserProgress.objects.filter(
            user=request.user,
            milestone__career_path=path,
            completed=True
        ).count()

        if milestones > 0:
            path_progress.append({
                'path': path,
                'total': milestones,
                'completed': completed,
                'percentage': round((completed / milestones) * 100),
            })
            total_milestones += milestones
            total_completed += completed

    overall_percentage = round((total_completed / total_milestones) * 100) if total_milestones > 0 else 0

    return render(request, 'roadmap/progress.html', {
        'path_progress': path_progress,
        'total_milestones': total_milestones,
        'total_completed': total_completed,
        'overall_percentage': overall_percentage,
    })
