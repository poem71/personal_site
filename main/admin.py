from django.contrib import admin
from .models import PersonalInfo

@admin.register(PersonalInfo)
class PersonalInfoAdmin(admin.ModelAdmin):
    list_display = ['name', 'title', 'email', 'created_at']
    list_filter = ['created_at']
    search_fields = ['name', 'title', 'email']
    fieldsets = (
        ('اطلاعات شخصی', {
            'fields': ('name', 'title', 'avatar')
        }),
        ('بیوگرافی', {
            'fields': ('short_bio', 'full_bio')
        }),
        ('اطلاعات تماس', {
            'fields': ('email', 'phone')
        }),
        ('شبکه‌های اجتماعی', {
            'fields': ('github', 'linkedin', 'twitter', 'telegram'),
            'classes': ('collapse',)
        }),
        ('فایل‌ها', {
            'fields': ('resume',)
        })
    )