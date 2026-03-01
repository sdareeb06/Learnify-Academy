from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Course(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    thumbnail = models.ImageField(upload_to='thumbnails/')
    instructor = models.CharField(max_length=100)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)

    def __str__(self):
        return self.title




class ContactInquiry(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20, blank=True, null=True)
    message = models.TextField(blank=True, null=True)
    course_interest = models.ForeignKey(Course, on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return self.name
    

from django.utils import timezone

class Blog(models.Model):
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    author = models.CharField(max_length=100)
    content = models.TextField()
    thumbnail1 = models.ImageField(upload_to='blog_thumbnails/', blank=True, null=True)
    thumbnail2 = models.ImageField(upload_to='blog_thumbnails/', blank=True, null=True)
    thumbnail3 = models.ImageField(upload_to='blog_thumbnails/', blank=True, null=True)
    created_at = models.DateTimeField(default=timezone.now)
    is_published = models.BooleanField(default=True)

    def __str__(self):
        return self.title

    # Property to return thumbnails as a list
    @property
    def thumbnails(self):
        return [t for t in [self.thumbnail1, self.thumbnail2, self.thumbnail3] if t]

# courses/models.py


class Module(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name="modules")
    week_number = models.PositiveIntegerField(default=1)
    content = models.TextField(default="")   # safe default

    class Meta:
        ordering = ["week_number"]

    def __str__(self):
        return f"Week {self.week_number}"




