from django.contrib.auth.models import User
from django.db import models
from django.utils.text import slugify
# Create your models here.

class Category(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(max_length=100, unique=True)
    description = models.TextField()

    def __str__(self):
        return self.name


class Content(models.Model):
    name = models.CharField(max_length=100)
    address = models.TextField()
    phone = models.TextField()
    email = models.TextField()
    map_link = models.TextField()

    def __str__(self):
        return self.name


class Department(models.Model):
    name = models.CharField(max_length=100)
    goals = models.TextField()
    activities = models.TextField()

    def __str__(self):
        return self.name


class DepartmentStaff(models.Model):
    department = models.ForeignKey(Department, on_delete=models.CASCADE, related_name="staff_members")
    full_name = models.CharField(max_length=100)
    position = models.CharField(max_length=100)
    biography = models.TextField()
    images = models.ImageField(upload_to='staff/')

    def __str__(self):
        return self.full_name


class Events(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    create_date = models.DateTimeField()
    is_planned = models.BooleanField(default=True)
    images = models.ImageField(upload_to='events/')

    def __str__(self):
        return self.title


class Post(models.Model):
    title = models.CharField(max_length=100)
    content = models.TextField()
    slug = models.SlugField(max_length=100, unique=True)
    excerpt_text = models.TextField()
    content_text = models.TextField()
    image = models.ImageField(upload_to='posts/')
    category = models.CharField(max_length=100)
    published_at = models.DateTimeField(auto_now_add=True)
    status = models.BooleanField(default=False)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title


class Resource(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    file = models.FileField(upload_to='resource/%Y/%m/%d')

    def __str__(self):
        return self.title


class Staff(models.Model):
    qualifications = models.TextField()
    experience = models.TextField()
    images = models.ImageField(upload_to='staff/')
    department = models.ForeignKey(Department, on_delete=models.CASCADE, related_name="staff")
    

    def __str__(self):
        return f"{self.department.name} staff"


class News(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    published_date = models.DateTimeField()
    images = models.ImageField(upload_to='news/')
    staff = models.ForeignKey(Staff, on_delete=models.CASCADE, related_name="news")

    def __str__(self):
        return self.title


class Article(models.Model):
    title = models.CharField(max_length=100)
    content = models.TextField()
    author = models.CharField(max_length=100)
    published_date = models.DateTimeField()
    staff = models.ForeignKey(Staff, on_delete=models.CASCADE, related_name="articles")

    def __str__(self):
        return self.title


class WorkSchedule(models.Model):
    day_of_week = models.CharField(max_length=20)
    start_time = models.TimeField()
    end_time = models.TimeField()
    staff = models.ForeignKey(Staff, on_delete=models.CASCADE, related_name="schedules")

    def __str__(self):
        return f"{self.staff} - {self.day_of_week}"