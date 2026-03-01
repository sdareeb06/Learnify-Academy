from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static

from courses import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path("", views.home, name="home"),
    path("courses/", views.courses_list, name="courses_list"),
    path('courses/<int:course_id>/modules/', views.course_modules, name="course_modules"),
    path('modules/', views.all_modules, name="all_modules"),
    path('blogs/<slug:slug>/', views.blog_detail, name='blog_detail'), 
    path("contact/", views.contact, name="contact"),
]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
