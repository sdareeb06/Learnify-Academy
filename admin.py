from django.contrib import admin
from .models import Category, Course, Module, ContactInquiry

admin.site.register(Category)
admin.site.register(Course)
admin.site.register(Module)
admin.site.register(ContactInquiry)

from django.contrib import admin
from .models import Blog

@admin.register(Blog)
class BlogAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'created_at', 'is_published')
    prepopulated_fields = {'slug': ('title',)}
    list_filter = ('is_published', 'created_at')
    search_fields = ('title', 'content', 'author')

from django.contrib import admin
from .models import Course, Module


class ModuleInline(admin.TabularInline):
    model = Module
    extra = 0  # extra rows nahi, hum auto banaenge
    fields = ("week_number", "content")
    readonly_fields = ("week_number",)  # user sirf content edit karega

    def get_queryset(self, request):
        qs = super().get_queryset(request)
        return qs.order_by("week_number")


class CourseAdmin(admin.ModelAdmin):
    list_display = ("title", "instructor", "category")
    inlines = [ModuleInline]

    def save_model(self, request, obj, form, change):
        super().save_model(request, obj, form, change)

        # agar naye course ke liye modules nahi bane
        if not obj.modules.exists():
            for week in range(1, 9):  # 8 weeks auto generate
                Module.objects.create(course=obj, week_number=week, content="")

