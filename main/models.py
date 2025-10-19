from django.db import models
from django.contrib.auth.models import User

class PersonalInfo(models.Model):
    name = models.CharField(max_length=100, verbose_name="نام کامل")
    title = models.CharField(max_length=200, verbose_name="عنوان شغلی")
    short_bio = models.TextField(max_length=300, verbose_name="بیوگرافی کوتاه")
    full_bio = models.TextField(verbose_name="بیوگرافی کامل")
    email = models.EmailField(verbose_name="ایمیل")
    phone = models.CharField(max_length=15, blank=True, verbose_name="تلفن")
    avatar = models.ImageField(upload_to='avatars/', verbose_name="عکس پروفایل")
    resume = models.FileField(upload_to='resumes/', verbose_name="رزومه")

    # شبکه‌های اجتماعی
    github = models.URLField(blank=True, verbose_name="گیت‌هاب")
    linkedin = models.URLField(blank=True, verbose_name="لینکدین")
    twitter = models.URLField(blank=True, verbose_name="توییتر")
    telegram = models.URLField(blank=True, verbose_name="تلگرام")

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "اطلاعات شخصی"
        verbose_name_plural = "اطلاعات شخصی"

    def __str__(self):
        return self.name


class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, verbose_name="کاربر")
    bio = models.TextField(blank=True, verbose_name="بیوگرافی")
    phone = models.CharField(max_length=15, blank=True, verbose_name="تلفن")
    avatar = models.ImageField(upload_to='user_avatars/', blank=True, null=True, verbose_name="عکس پروفایل")

    # شبکه‌های اجتماعی
    github = models.URLField(blank=True, verbose_name="گیت‌هاب")
    linkedin = models.URLField(blank=True, verbose_name="لینکدین")
    twitter = models.URLField(blank=True, verbose_name="توییتر")

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "پروفایل کاربر"
        verbose_name_plural = "پروفایل کاربران"

    def __str__(self):
        return f"پروفایل {self.user.email}"