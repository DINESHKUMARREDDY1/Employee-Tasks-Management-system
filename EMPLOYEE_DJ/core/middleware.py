from core.models import ActivityLog

class ActivityLogMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        response = self.get_response(request)
        
        if request.user.is_authenticated and request.method in ['POST', 'PUT', 'DELETE']:
            # Log significant actions
            action = f"{request.method} {request.path}"
            ActivityLog.objects.create(
                user=request.user,
                action=action,
                details=f"Status: {response.status_code}"
            )
            
        return response
