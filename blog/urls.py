from django.urls import path, include
from rest_framework import permissions
from rest_framework.authtoken.views import obtain_auth_token
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from drf_yasg.views import get_schema_view
from drf_yasg import openapi
from django.contrib.auth import views as auth_views
from accounts.views import login_view
from . import views
from .views import (
    RegisterView,
)

app_name = "blog"

schema_view = get_schema_view(
    openapi.Info(
        title="Sirdaro Viloyati Pedogogik",
        default_version='v1',
        description="Blog API with JWT Authentication",
    ),
    public=True,
    permission_classes=(permissions.AllowAny,),
)

urlpatterns = [
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),

    path('swagger/', schema_view.with_ui('swagger', cache_timeout=0), name='schema-swagger-ui'),

    # Category, Content, Department, Event, Resource, Staff, News, Article, Work Schedule URLs
    path("categories/", views.CategoryList.as_view(), name="category_list"),
    path("categories/<int:pk>/", views.CategoryDetail.as_view(), name="category_detail"),
    path("contents/", views.ContentList.as_view(), name="content_list"),
    path("contents/<int:pk>/", views.ContentDetail.as_view(), name="content_detail"),
    path("departments/", views.DepartmentList.as_view(), name="department_list"),
    path("departments/<int:pk>/", views.DepartmentDetail.as_view(), name="department_detail"),
    path("department-staff/", views.DepartmentStaffList.as_view(), name="department_staff_list"),
    path("department-staff/<int:pk>/", views.DepartmentStaffDetail.as_view(), name="department_staff_detail"),
    path("events/", views.EventsList.as_view(), name="events_list"),
    path("events/<int:pk>/", views.EventsDetail.as_view(), name="events_detail"),


    path('', views.home, name='home'),
    path('post/create/', views.post_create, name='post_create'),
    path('post/<int:pk>/', views.post_detail, name='post_detail'),
    path('post/<int:pk>/update/', views.post_update, name='post_update'),
    path('post/<int:pk>/delete/', views.post_delete, name='post_delete'),


    path("resources/", views.ResourceList.as_view(), name="resource_list"),
    path("resources/<int:pk>/", views.ResourceDetail.as_view(), name="resource_detail"),
    path("staff/", views.StaffList.as_view(), name="staff_list"),
    path("staff/<int:pk>/", views.StaffDetail.as_view(), name="staff_detail"),
    path("news/", views.NewsList.as_view(), name="news_list"),
    path("news/<int:pk>/", views.NewsDetail.as_view(), name="news_detail"),


    path("articles/", views.ArticleList.as_view(), name="article_list"),
    path("articles/<int:pk>/", views.ArticleDetail.as_view(), name="article_detail"),
    path("work-schedules/", views.WorkScheduleList.as_view(), name="work_schedule_list"),
    path("work-schedules/<int:pk>/", views.WorkScheduleDetail.as_view(), name="work_schedule_detail"),

    # Protected view
    path('protected/', views.ProtectedView.as_view(), name='protected-view'),


    path('api/register/', RegisterView.as_view(), name='register'),
    path("api/account/auth/", include("dj_rest_auth.urls"), name='auth'),
    path("api/account/auth/registration/", include("dj_rest_auth.registration.urls"), name='registration'),
    path("api/account/auth/", include("allauth.socialaccount.urls"), name='allauth_socialaccount'),
    path('login/', login_view, name='login'),


    path('api-token-auth/', obtain_auth_token, name='api_token_auth'),
    path('accounts/logout/', auth_views.LogoutView.as_view(), name='logout'),
]