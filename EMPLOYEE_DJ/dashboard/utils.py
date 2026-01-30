import pandas as pd
from tasks.models import Task, Project
from django.utils import timezone

def get_task_analytics():
    tasks = Task.objects.all().values('status', 'priority', 'deadline')
    if not tasks:
        return {}
    
    df = pd.DataFrame(list(tasks))
    
    # Status Distribution
    status_counts = df['status'].value_counts().to_dict()
    
    # Priority Distribution
    priority_counts = df['priority'].value_counts().to_dict()
    
    # Overdue Tasks
    df['deadline'] = pd.to_datetime(df['deadline'])
    now = timezone.now()
    # Ensure df['deadline'] is aware if it's not already
    if df['deadline'].dt.tz is None:
        df['deadline'] = df['deadline'].dt.tz_localize('UTC')
    
    overdue_count = len(df[(df['deadline'] < now) & (df['status'] != 'COMPLETED')])
    
    return {
        'status_counts': status_counts,
        'priority_counts': priority_counts,
        'overdue_count': overdue_count,
        'total_tasks': len(df)
    }

def get_project_analytics():
    projects = Project.objects.all()
    project_data = []
    
    for project in projects:
        tasks = project.tasks.all()
        total = tasks.count()
        completed = tasks.filter(status='COMPLETED').count()
        completion_rate = (completed / total * 100) if total > 0 else 0
        
        project_data.append({
            'name': project.name,
            'completion_rate': round(completion_rate, 2)
        })
    
    return project_data
