from django.db import models
from django.conf import settings

class Report(models.Model):
    REPORT_TYPES = (
        ('TASK_STATUS', 'Task Status Report'),
        ('PROJECT_COMPLETION', 'Project Completion Report'),
        ('EMPLOYEE_PERFORMANCE', 'Employee Performance Report'),
    )
    
    generated_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    report_type = models.CharField(max_length=50, choices=REPORT_TYPES)
    file_path = models.FileField(upload_to='reports/')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.report_type} by {self.generated_by.email}"

class ActivityLog(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True)
    action = models.CharField(max_length=255)
    timestamp = models.DateTimeField(auto_now_add=True)
    details = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"{self.user.email if self.user else 'System'} - {self.action} at {self.timestamp}"
