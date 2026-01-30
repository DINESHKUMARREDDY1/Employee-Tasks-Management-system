from django.urls import path
from . import views

urlpatterns = [
    path('', views.chatbot_home, name='chatbot_home'),
    path('ask/', views.get_ai_response, name='get_ai_response'),
]
