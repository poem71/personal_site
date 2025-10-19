from .models import PersonalInfo

def personal_info_context(request):
    """Context processor برای پاس دادن اطلاعات شخصی به همه templates"""
    return {
        'personal_info': PersonalInfo.objects.first()
    }