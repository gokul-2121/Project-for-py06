from django.db import models
from django.contrib.auth.models import User


class Quiz(models.Model):
    """A skill assessment quiz."""
    title = models.CharField(max_length=200)
    description = models.TextField()
    career_category = models.CharField(max_length=100, blank=True, default='General')
    created_at = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)

    def question_count(self):
        return self.questions.count()

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = 'Quiz'
        verbose_name_plural = 'Quizzes'
        ordering = ['-created_at']


class Question(models.Model):
    """A question within a quiz."""
    quiz = models.ForeignKey(Quiz, on_delete=models.CASCADE, related_name='questions')
    question_text = models.TextField()
    order = models.IntegerField(default=0)

    def __str__(self):
        return f'Q{self.order}: {self.question_text[:60]}'

    class Meta:
        ordering = ['order']


class Choice(models.Model):
    """A choice/answer for a question."""
    question = models.ForeignKey(Question, on_delete=models.CASCADE, related_name='choices')
    choice_text = models.CharField(max_length=300)
    career_tag = models.CharField(
        max_length=50,
        help_text='Career category this choice maps to (e.g., data_science, web_dev)'
    )
    weight = models.IntegerField(
        default=1,
        help_text='Weight/score for this choice (1-5)'
    )

    def __str__(self):
        return f'{self.choice_text} -> {self.career_tag} (w:{self.weight})'


class UserResponse(models.Model):
    """Stores a user's quiz results and AI recommendations."""
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='quiz_responses')
    quiz = models.ForeignKey(Quiz, on_delete=models.CASCADE)
    answers = models.JSONField(default=dict, help_text='Stores question_id: choice_id mapping')
    scores = models.JSONField(default=dict, help_text='Career tag scores from AI engine')
    recommended_career = models.CharField(max_length=200, blank=True, default='')
    recommendations = models.JSONField(default=list, help_text='List of career recommendations')
    taken_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.user.username} - {self.quiz.title} ({self.taken_at.strftime("%Y-%m-%d")})'

    class Meta:
        ordering = ['-taken_at']
