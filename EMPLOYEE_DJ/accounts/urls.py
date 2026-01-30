from django.urls import path
from . import views

urlpatterns = [
    path('', views.login_view, name='login'), # Root maps to login
    path('signup/', views.signup_view, name='signup'),
    path('login/', views.login_view, name='login_alt'), # Keep alt name or just remove one
    path('logout/', views.logout_view, name='logout'),
    path('dashboard-redirect/', views.dashboard_redirect, name='dashboard_redirect'),
    path('profile/', views.profile_view, name='profile'),
]
