from django.urls import path
from django.contrib.auth import views as auth_views

from accounts.views import register_view, login_view
from blog import views


urlpatterns = [
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='/'), name='logout'),
    path('register/', register_view, name='register'),
    path('login/', login_view, name='login'),
    path('', views.home, name='home'),


]