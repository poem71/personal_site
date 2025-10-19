from django.contrib import admin
from .models import Project


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ['title', 'featured', 'created_at']
    list_filter = ['featured', 'created_at']
    search_fields = ['title', 'technologies']
    list_editable = ['featured']

    fieldsets = (
        ('اطلاعات اصلی', {
            'fields': ('title', 'featured')
        }),
        ('توضیحات', {
            'fields': ('short_description', 'description')
        }),
        ('مدیا', {
            'fields': ('image',)
        }),
        ('تکنولوژی‌ها', {
            'fields': ('technologies',)
        }),
        ('لینک‌ها', {
            'fields': ('project_url', 'github_url')
        })
    )