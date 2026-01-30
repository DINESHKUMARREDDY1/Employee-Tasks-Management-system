from django.urls import path
from . import views

urlpatterns = [
    # Projects
    path('projects/', views.ProjectListView.as_view(), name='project_list'),
    path('projects/create/', views.ProjectCreateView.as_view(), name='project_create'),
    path('projects/<int:pk>/', views.ProjectDetailView.as_view(), name='project_detail'),
    path('projects/<int:pk>/update/', views.ProjectUpdateView.as_view(), name='project_update'),
    path('projects/<int:pk>/delete/', views.ProjectDeleteView.as_view(), name='project_delete'),

    # Tasks
    path('tasks/', views.TaskListView.as_view(), name='task_list'),
    path('tasks/create/', views.TaskCreateView.as_view(), name='task_create'),
    path('tasks/<int:pk>/', views.TaskDetailView.as_view(), name='task_detail'),
    path('tasks/<int:pk>/update/', views.TaskUpdateView.as_view(), name='task_update'),
    path('tasks/<int:pk>/delete/', views.TaskDeleteView.as_view(), name='task_delete'),

    # Employee Specific
    path('my-tasks/', views.MyTasksListView.as_view(), name='my_tasks'),
    path('tasks/<int:pk>/status-update/', views.TaskStatusUpdateView.as_view(), name='task_status_update'),
    path('tasks/export/<str:format>/', views.export_tasks, name='export_tasks'),
    path('tasks/<int:pk>/comment/', views.add_comment, name='add_comment'),
]
