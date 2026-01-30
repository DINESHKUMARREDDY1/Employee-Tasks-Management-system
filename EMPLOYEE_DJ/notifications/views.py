from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import Notification

@login_required
def notification_list(request):
    notifications = request.user.notifications.all().order_by('-created_at')
    # Mark all as read when viewed? 
    # notifications.update(is_read=True)
    return render(request, 'notifications/notification_list.html', {'notifications': notifications})
