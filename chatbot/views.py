import json
from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .bot_engine import get_response


def chat_page(request):
    """Render the chat interface."""
    return render(request, 'chatbot/chat.html')


def chat_api(request):
    """Handle chat messages via AJAX and return bot responses."""
    if request.method != 'POST':
        return JsonResponse({'error': 'POST required'}, status=405)

    try:
        data = json.loads(request.body)
        user_message = data.get('message', '').strip()
    except (json.JSONDecodeError, AttributeError):
        user_message = request.POST.get('message', '').strip()

    if not user_message:
        return JsonResponse({
            'response': "Please type a message! I'm here to help with career guidance.",
            'suggestions': ['Help', 'Tell me about data science'],
        })

    # Get bot response
    result = get_response(user_message)

    return JsonResponse(result)
