from rest_framework import permissions
from rest_framework.viewsets import ModelViewSet
from .serializers import *
from rest_framework.permissions import AllowAny, IsAuthenticated, IsAuthenticatedOrReadOnly
from rest_framework_simplejwt.authentication import JWTAuthentication
from .models import  Category, Content, Department, DepartmentStaff, Events, Resource, Staff, News, Article, WorkSchedule
from .serializers import (
    PostSerializer, CategorySerializer, ContentSerializer, DepartmentSerializer,
    DepartmentStaffSerializer, EventsSerializer, ResourceSerializer, StaffSerializer,
    NewsSerializer, ArticleSerializer, WorkScheduleSerializer, RegisterSerializer)
from .permissions import MyPermission, IsOwnerOrReadOnly
from rest_framework.views import APIView
from rest_framework.response import Response
from django.contrib.auth.models import User
from django.contrib.auth.hashers import make_password
from django.contrib.auth.decorators import login_required, user_passes_test
from django.shortcuts import get_object_or_404, redirect, render
from .models import Post
from .forms import PostForm



def index(request):
    posts = Post.objects.filter(status=True).order_by('-published_at')
    return render(request, 'index.html', {'posts': posts})


def post_detail(request, pk):
    post = get_object_or_404(Post, pk=pk)
    return render(request, 'post_detail.html', {'post': post})



def admin_check(user):
    return user.is_superuser

@login_required
@user_passes_test(admin_check)
def post_create(request):
    if request.method == "POST":
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect("home")
    return redirect('blog:post_detail', pk=post.pk)


def home(request):
    posts = Post.objects.all()
    print("POST COUNT:", posts.count())
    for post in posts:
        print(post.title, post.status)
    return render(request, 'home.html', {'posts': posts})


def post_update(request, pk):
    post = get_object_or_404(Post, pk=pk)
    form = PostForm(instance=post)

    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES, instance=post)
        if form.is_valid():
            form.save()
            return redirect('blog:post_detail', pk=post.pk)

    return render(request, 'post_update.html', {'form': form, 'post': post})  # 👈 post uzatilmoqda



@login_required
@user_passes_test(admin_check)
def post_delete(request, pk):
    post = get_object_or_404(Post, pk=pk)

    if request.method == "POST":
        post.delete()
        return redirect('blog:home')  # yoki boshqa sahifa

    return render(request, 'post_delete.html', {'post': post})




class GenericListCreateView(generics.ListCreateAPIView):
    """Mixin for ListCreateAPIView"""
    pass


def register(request):
    return render(request, "accounts/register.html")


def verify(request):
    return render(request, "accounts/verify.html")


class GenericRetrieveUpdateDestroyView(generics.RetrieveUpdateDestroyAPIView):
    """Mixin for RetrieveUpdateDestroyAPIView"""
    lookup_field = 'pk'


class CategoryList(GenericListCreateView):
    queryset = Category.objects.all()
    permission_classes = [MyPermission]
    serializer_class = CategorySerializer


class PostListCreateView(generics.ListCreateAPIView):
    queryset = Post.objects.all()
    serializer_class = PostSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

class CategoryDetail(GenericRetrieveUpdateDestroyView):
    queryset = Category.objects.all()
    permission_classes = [MyPermission]
    serializer_class = CategorySerializer


class ContentList(GenericListCreateView):
    queryset = Content.objects.all()
    permission_classes = [MyPermission]
    serializer_class = ContentSerializer


class ContentDetail(GenericRetrieveUpdateDestroyView):
    queryset = Content.objects.all()
    permission_classes = [MyPermission]
    serializer_class = ContentSerializer


class DepartmentList(GenericListCreateView):
    queryset = Department.objects.all()
    permission_classes = [MyPermission]
    serializer_class = DepartmentSerializer


class DepartmentDetail(GenericRetrieveUpdateDestroyView):
    queryset = Department.objects.all()
    permission_classes = [MyPermission]
    serializer_class = DepartmentSerializer


class DepartmentStaffList(GenericListCreateView):
    queryset = DepartmentStaff.objects.all()
    permission_classes = [MyPermission]
    serializer_class = DepartmentStaffSerializer


class DepartmentStaffDetail(GenericRetrieveUpdateDestroyView):
    queryset = DepartmentStaff.objects.all()
    permission_classes = [MyPermission]
    serializer_class = DepartmentStaffSerializer


class EventsList(GenericListCreateView):
    queryset = Events.objects.all()
    permission_classes = [MyPermission]
    serializer_class = EventsSerializer


class EventsDetail(GenericRetrieveUpdateDestroyView):
    queryset = Events.objects.all()
    permission_classes = [MyPermission]
    serializer_class = EventsSerializer


class PostList(GenericListCreateView):
    queryset = Post.objects.all().order_by('-published_at')
    permission_classes = [AllowAny] #MyPermission
    permission_classes = [IsAuthenticatedOrReadOnly,IsOwnerOrReadOnly]
    serializer_class = PostSerializer


class PostDetail(GenericRetrieveUpdateDestroyView):
    queryset = Post.objects.all()
    permission_classes = [MyPermission]
    serializer_class = PostSerializer


class ResourceList(GenericListCreateView):
    queryset = Resource.objects.all()
    permission_classes = [MyPermission]
    serializer_class = ResourceSerializer


class ResourceDetail(GenericRetrieveUpdateDestroyView):
    queryset = Resource.objects.all()
    permission_classes = [MyPermission]
    serializer_class = ResourceSerializer


class StaffList(GenericListCreateView):
    queryset = Staff.objects.all()
    permission_classes = [MyPermission]
    serializer_class = StaffSerializer


class StaffDetail(GenericRetrieveUpdateDestroyView):
    queryset = Staff.objects.all()
    permission_classes = [MyPermission]
    serializer_class = StaffSerializer


class NewsList(GenericListCreateView):
    queryset = News.objects.all().order_by('-published_date')
    permission_classes = [MyPermission]
    serializer_class = NewsSerializer


class NewsDetail(GenericRetrieveUpdateDestroyView):
    queryset = News.objects.all()
    permission_classes = [MyPermission]
    serializer_class = NewsSerializer


class ArticleList(GenericListCreateView):
    queryset = Article.objects.all()
    permission_classes = [MyPermission]
    serializer_class = ArticleSerializer


class ArticleDetail(GenericRetrieveUpdateDestroyView):
    queryset = Article.objects.all()
    permission_classes = [MyPermission]
    serializer_class = ArticleSerializer


class WorkScheduleList(GenericListCreateView):
    queryset = WorkSchedule.objects.all()
    permission_classes = [MyPermission]
    serializer_class = WorkScheduleSerializer


class WorkScheduleDetail(GenericRetrieveUpdateDestroyView):
    queryset = WorkSchedule.objects.all()
    permission_classes = [MyPermission]
    serializer_class = WorkScheduleSerializer


class ProtectedView(APIView):
    permission_classes = [IsAuthenticated]
    authentication_classes = [JWTAuthentication]
    def get(self, request):
        return Response({"message": "This is a protected view!"})



class RegisterView(APIView):
    permission_classes = [AllowAny]
    serializer_class = RegisterSerializer
    def post(self, request):
        username = request.data.get("username")
        email = request.data.get("email")
        password = request.data.get("password")

        if not username or not password:
            return Response({"error": "Username va password kiritilishi shart"}, status=400)

        if User.objects.filter(username=username).exists():
            return Response({"error": "Bu username allaqachon mavjud"}, status=400)

        user = User.objects.create(
            username=username,
            email=email,
            password=make_password(password)
        )
        return Response(
            {"message": "Foydalanuvchi muvaffaqiyatli yaratildi", "user_id": user.id}, status=201)



class UserListCreateView(generics.ListCreateAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    def get_permissions(self):
        if self.request.method in ["POST", "PUT", "PATCH", "DELETE"]:
            return [permissions.IsAdminUser()]
        elif self.request.method == "GET":
            return [permissions.IsAuthenticated()]
        return [permissions.AllowAny()]


class PostViewSet(ModelViewSet):
    queryset = Post.objects.all()
    serializer_class = PostSerializer
    permission_classes = [IsAuthenticatedOrReadOnly, IsOwnerOrReadOnly]


    def perform_create(self, serializer):
        serializer.save(author=self.request.user)



def add_post(request):
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save(commit=False)
            post.status = True  # post avtomatik chiqarilsin
            post.save()
            return redirect('post_list')
    else:
        form = PostForm()
    return render(request, 'add_post.html', {'form': form})

