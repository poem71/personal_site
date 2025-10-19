from django.db import models


class Post(models.Model):
    title = models.CharField(max_length=200, verbose_name="عنوان")
    slug = models.SlugField(unique=True, verbose_name="اسلاگ")
    content = models.TextField(verbose_name="محتوا")
    excerpt = models.TextField(max_length=300, verbose_name="چکیده")
    image = models.ImageField(upload_to='blog/', verbose_name="تصویر")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_published = models.BooleanField(default=False, verbose_name="منتشر شده")

    class Meta:
        verbose_name = "پست"
        verbose_name_plural = "پست‌ها"
        ordering = ['-created_at']

    def __str__(self):
        return self.title