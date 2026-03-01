from django.shortcuts import render, get_object_or_404
from .models import Course, ContactInquiry
from django.http import HttpResponseRedirect
from django.urls import reverse

from django.shortcuts import render
from .models import Course

def home(request):
    courses = Course.objects.all()[:6]
    return render(request, "courses/home.html", {"courses": courses})


from django.shortcuts import render, get_object_or_404
from .models import Blog, Course

def courses_list(request):
    courses = Course.objects.all()
    blogs = Blog.objects.filter(is_published=True).order_by('-created_at')[:3]  # latest 3 blogs
    return render(request, "courses/courses_list.html", {"courses": courses, "blogs": blogs})

def blog_detail(request, slug):
    blog = get_object_or_404(Blog, slug=slug)
    return render(request, "courses/blog_detail.html", {"blog": blog})


def contact(request):
    if request.method == "POST":
        ContactInquiry.objects.create(
            name=request.POST.get("name"),
            email=request.POST.get("email"),
            phone=request.POST.get("phone"),
            message=request.POST.get("message"),
        )
        return HttpResponseRedirect(reverse("home"))
    return render(request, "courses/contact.html")


from django.shortcuts import render, get_object_or_404
from .models import Course

from django.shortcuts import render, get_object_or_404
from .models import Course


def course_modules(request, course_id):
    course = get_object_or_404(Course, id=course_id)
    modules = course.modules.all()  # related_name="modules"
    return render(request, "courses/modules.html", {"course": course, "modules": modules})


# courses/views.py
from .models import Module

from django.shortcuts import render
from .models import Module

def all_modules(request):
    modules = Module.objects.all().order_by("course", "week_number")
    return render(request, "courses/all_modules.html", {"modules": modules})


