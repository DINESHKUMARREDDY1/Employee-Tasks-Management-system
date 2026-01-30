from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .utils import get_task_analytics, get_project_analytics
import json

@login_required
def admin_dashboard(request):
    task_stats = get_task_analytics()
    project_stats = get_project_analytics()
    
    context = {
        'task_stats': json.dumps(task_stats.get('status_counts', {})),
        'priority_stats': json.dumps(task_stats.get('priority_counts', {})),
        'overdue_count': task_stats.get('overdue_count', 0),
        'total_tasks': task_stats.get('total_tasks', 0),
        'projects': project_stats,
    }
    return render(request, 'dashboard/admin_db.html', context)

@login_required
def manager_dashboard(request):
    # Manager sees stats for their assigned projects/teams (for now all for demo)
    task_stats = get_task_analytics()
    context = {
        'task_stats': json.dumps(task_stats.get('status_counts', {})),
        'total_tasks': task_stats.get('total_tasks', 0),
    }
    return render(request, 'dashboard/manager_db.html', context)

@login_required
def employee_dashboard(request):
    # Employee sees their own task stats
    from tasks.models import Task
    tasks = Task.objects.filter(assigned_to=request.user)
    total = tasks.count()
    completed = tasks.filter(status='COMPLETED').count()
    context = {
        'total_tasks': total,
        'completed_tasks': completed,
        'pending_tasks': total - completed,
    }
    return render(request, 'dashboard/employee_db.html', context)
