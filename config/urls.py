from django.contrib import admin
from django.urls import path, include

from accounts.views import register_view, login_view
from blog.serializers import RegisterAPIView
from blog.views import UserListCreateView, RegisterView
from blog.views import home
from django.conf import settings
from django.conf.urls.static import static
from django.contrib.auth import views as auth_views


urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/", include(("blog.urls", "api"), namespace="api")),
    path('api-auth/', include('rest_framework.urls')),
    path("users/", UserListCreateView.as_view(), name="user-list-create"),
    path('', home, name='home'),
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('register/', RegisterView.as_view(), name='register'),
    path('register/', register_view, name='register'),
    path('api/register/', RegisterAPIView.as_view(), name='api_register'),
    path('accounts/', include('accounts.urls')),
    path('login/', login_view, name='login'),
    path('accounts/logout/', auth_views.LogoutView.as_view(next_page='/'), name='logout'),

]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)