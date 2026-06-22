from django.db import models
from django.contrib.auth.models import User


class CareerPath(models.Model):
    """A career learning path with milestones."""

    DIFFICULTY_CHOICES = [
        ('beginner', 'Beginner'),
        ('intermediate', 'Intermediate'),
        ('advanced', 'Advanced'),
    ]

    name = models.CharField(max_length=200)
    description = models.TextField()
    icon = models.CharField(max_length=50, default='fa-road', help_text='Font Awesome icon class')
    color = models.CharField(max_length=20, default='#4f8ef7', help_text='Hex color code')
    estimated_duration = models.CharField(max_length=50, default='3-6 months')
    difficulty_level = models.CharField(max_length=20, choices=DIFFICULTY_CHOICES, default='beginner')
    created_at = models.DateTimeField(auto_now_add=True)

    def milestone_count(self):
        return self.milestones.count()

    def __str__(self):
        return self.name

    class Meta:
        ordering = ['name']
        verbose_name = 'Career Path'
        verbose_name_plural = 'Career Paths'


class Milestone(models.Model):
    """A learning milestone within a career path."""
    career_path = models.ForeignKey(CareerPath, on_delete=models.CASCADE, related_name='milestones')
    title = models.CharField(max_length=200)
    description = models.TextField()
    resources = models.TextField(
        blank=True,
        default='',
        help_text='Comma-separated list of resource URLs or descriptions'
    )
    order = models.IntegerField(default=0)

    def get_resources_list(self):
        """Return resources as a list."""
        if not self.resources:
            return []
        return [r.strip() for r in self.resources.split(',') if r.strip()]

    def __str__(self):
        return f'{self.career_path.name} - {self.title}'

    class Meta:
        ordering = ['order']


class UserProgress(models.Model):
    """Tracks a user's progress on milestones."""
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='progress')
    milestone = models.ForeignKey(Milestone, on_delete=models.CASCADE, related_name='user_progress')
    completed = models.BooleanField(default=False)
    completed_at = models.DateTimeField(null=True, blank=True)
    notes = models.TextField(blank=True, default='')

    def __str__(self):
        status = '✓' if self.completed else '○'
        return f'{status} {self.user.username} - {self.milestone.title}'

    class Meta:
        unique_together = ['user', 'milestone']
        verbose_name = 'User Progress'
        verbose_name_plural = 'User Progress'
