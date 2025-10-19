from django.db import models


class Project(models.Model):
    title = models.CharField(max_length=200, verbose_name="عنوان پروژه")
    description = models.TextField(verbose_name="توضیحات")
    short_description = models.CharField(max_length=150, verbose_name="توضیح کوتاه")
    image = models.ImageField(upload_to='portfolio/', verbose_name="تصویر")
    technologies = models.CharField(max_length=300, verbose_name="تکنولوژی‌ها")
    project_url = models.URLField(blank=True, verbose_name="لینک پروژه")
    github_url = models.URLField(blank=True, verbose_name="لینک گیت‌هاب")
    featured = models.BooleanField(default=False, verbose_name="پروژه ویژه")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "پروژه"
        verbose_name_plural = "پروژه‌ها"
        ordering = ['-created_at']

    def __str__(self):
        return self.title