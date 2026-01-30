from django.test import TestCase, Client
from django.urls import reverse
from accounts.models import User
from .models import Project, Task, Comment
from django.utils import timezone

class TaskModelTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(email='test@example.com', password='password123', role='EMPLOYEE')
        self.project = Project.objects.create(
            name='Test Project',
            description='Test Description',
            start_date=timezone.now().date(),
            end_date=timezone.now().date() + timezone.timedelta(days=7)
        )
        self.task = Task.objects.create(
            project=self.project,
            title='Test Task',
            description='Test Task Description',
            assigned_to=self.user,
            deadline=timezone.now() + timezone.timedelta(days=1)
        )

    def test_task_creation(self):
        self.assertEqual(self.task.title, 'Test Task')
        self.assertEqual(self.task.status, 'TODO')

    def test_comment_sentiment(self):
        comment = Comment.objects.create(task=self.task, author=self.user, content='This is a great task')
        # Since we use mock logic or real AI, we just check if sentiment is filled
        self.assertIsNotNone(comment.sentiment)

class TaskViewTest(TestCase):
    def setUp(self):
        self.admin = User.objects.create_user(email='admin@example.com', password='password123', role='ADMIN')
        self.employee = User.objects.create_user(email='emp@example.com', password='password123', role='EMPLOYEE')
        self.client = Client()
        self.project = Project.objects.create(
            name='Admin Project',
            description='Admin Description',
            start_date=timezone.now().date(),
            end_date=timezone.now().date() + timezone.timedelta(days=7)
        )

    def test_project_list_access(self):
        self.client.login(email='emp@example.com', password='password123')
        response = self.client.get(reverse('project_list'))
        self.assertEqual(response.status_code, 200)

    def test_task_create_permission(self):
        # Employee should not be able to access task creation
        self.client.login(email='emp@example.com', password='password123')
        response = self.client.get(reverse('task_create'))
        self.assertEqual(response.status_code, 403)

        # Admin should be able to access
        self.client.login(email='admin@example.com', password='password123')
        response = self.client.get(reverse('task_create'))
        self.assertEqual(response.status_code, 200)
