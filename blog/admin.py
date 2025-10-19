from django.contrib import admin
from .models import Post


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ['title', 'is_published', 'created_at']
    list_filter = ['is_published', 'created_at']
    search_fields = ['title', 'content']
    list_editable = ['is_published']
    prepopulated_fields = {'slug': ('title',)}

    fieldsets = (
        ('اطلاعات اصلی', {
            'fields': ('title', 'slug', 'is_published')
        }),
        ('محتوا', {
            'fields': ('excerpt', 'content')
        }),
        ('تصویر', {
            'fields': ('image',)
        })
    )