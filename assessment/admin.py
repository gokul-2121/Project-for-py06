from django.contrib import admin
from .models import Quiz, Question, Choice, UserResponse


class ChoiceInline(admin.TabularInline):
    model = Choice
    extra = 4


class QuestionInline(admin.StackedInline):
    model = Question
    extra = 1
    show_change_link = True


@admin.register(Quiz)
class QuizAdmin(admin.ModelAdmin):
    list_display = ['title', 'career_category', 'question_count', 'is_active', 'created_at']
    list_filter = ['is_active', 'career_category']
    inlines = [QuestionInline]


@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = ['quiz', 'question_text', 'order']
    list_filter = ['quiz']
    inlines = [ChoiceInline]


@admin.register(UserResponse)
class UserResponseAdmin(admin.ModelAdmin):
    list_display = ['user', 'quiz', 'recommended_career', 'taken_at']
    list_filter = ['quiz', 'taken_at']
    readonly_fields = ['answers', 'scores', 'recommendations']
