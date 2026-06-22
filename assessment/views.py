from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Quiz, Question, UserResponse
from .ai_engine import analyze_responses


def quiz_list(request):
    """Display all available quizzes."""
    quizzes = Quiz.objects.filter(is_active=True)
    return render(request, 'assessment/quiz_list.html', {'quizzes': quizzes})


@login_required
def take_quiz(request, quiz_id):
    """Take a quiz - display all questions."""
    quiz = get_object_or_404(Quiz, id=quiz_id, is_active=True)
    questions = quiz.questions.prefetch_related('choices').all()

    if request.method == 'POST':
        # Collect answers
        answers = {}
        for question in questions:
            answer = request.POST.get(f'question_{question.id}')
            if answer:
                answers[str(question.id)] = answer

        # Check if all questions answered
        if len(answers) < questions.count():
            messages.warning(request, 'Please answer all questions before submitting.')
            return render(request, 'assessment/quiz.html', {
                'quiz': quiz,
                'questions': questions,
                'answers': answers,
            })

        # Run AI analysis
        result = analyze_responses(quiz, answers)

        # Save response
        user_response = UserResponse.objects.create(
            user=request.user,
            quiz=quiz,
            answers=answers,
            scores=result['scores'],
            recommended_career=result['top_career'],
            recommendations=result['recommendations'],
        )

        messages.success(request, 'Quiz completed! Check out your AI career recommendations below.')
        return redirect('quiz_results', response_id=user_response.id)

    return render(request, 'assessment/quiz.html', {
        'quiz': quiz,
        'questions': questions,
        'answers': {},
    })


@login_required
def quiz_results(request, response_id):
    """Display quiz results with AI recommendations."""
    response = get_object_or_404(UserResponse, id=response_id, user=request.user)
    return render(request, 'assessment/results.html', {'response': response})
