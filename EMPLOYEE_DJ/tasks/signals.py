from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Task
from notifications.models import Notification
from channels.layers import get_channel_layer
from asgiref.sync import async_to_sync

@receiver(post_save, sender=Task)
def create_task_notification(sender, instance, created, **kwargs):
    if created:
        message = f"New task assigned: {instance.title} in project {instance.project.name}"
        # Save to DB
        Notification.objects.create(
            user=instance.assigned_to,
            message=message
        )
        
        # Send real-time via Channels
        channel_layer = get_channel_layer()
        group_name = f"user_{instance.assigned_to.id}"
        async_to_sync(channel_layer.group_send)(
            group_name,
            {
                'type': 'send_notification',
                'message': message
            }
        )
    else:
        # notification for status update
        pass
