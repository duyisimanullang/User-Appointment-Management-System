from django.urls import path
from . import views

app_name = 'users'

urlpatterns = [
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('api/<int:user_id>/', views.user_profile_api, name='user_api'),
    path('api/', views.user_profile_api, name='current_user_api'),
    path('profile/', views.profile_view, name='profile'),
]
