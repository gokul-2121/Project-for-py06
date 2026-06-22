from django.contrib import admin
from .models import CareerPath, Milestone, UserProgress


class MilestoneInline(admin.TabularInline):
    model = Milestone
    extra = 1


@admin.register(CareerPath)
class CareerPathAdmin(admin.ModelAdmin):
    list_display = ['name', 'difficulty_level', 'estimated_duration', 'milestone_count']
    list_filter = ['difficulty_level']
    inlines = [MilestoneInline]


@admin.register(Milestone)
class MilestoneAdmin(admin.ModelAdmin):
    list_display = ['title', 'career_path', 'order']
    list_filter = ['career_path']


@admin.register(UserProgress)
class UserProgressAdmin(admin.ModelAdmin):
    list_display = ['user', 'milestone', 'completed', 'completed_at']
    list_filter = ['completed', 'milestone__career_path']
