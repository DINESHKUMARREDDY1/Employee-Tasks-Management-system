from django.shortcuts import render
from django.http import JsonResponse
from django.contrib.auth.decorators import login_required
from core.ai_engine import chat_response
from tasks.models import Task, Project

@login_required
def chatbot_home(request):
    return render(request, 'chatbot/chat.html')

@login_required
def get_ai_response(request):
    if request.method == 'POST':
        user_message = request.POST.get('message', '')
        
        # Get some context (e.g., user's tasks)
        user_tasks = Task.objects.filter(assigned_to=request.user)[:5]
        task_list = ", ".join([t.title for t in user_tasks])
        context = f"User is {request.user.email} with roles {request.user.role}. Recent tasks: {task_list}"
        
        ai_reply = chat_response(user_message, context)
        return JsonResponse({'reply': ai_reply})
    return JsonResponse({'error': 'Invalid request'}, status=400)
