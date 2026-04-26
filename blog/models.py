from django.db import models
from django.urls import reverse
from django.db import models
from django.utils.text import slugify

class Tag(models.Model):
    name = models.CharField(max_length=50, unique=True, verbose_name='نام تَگ', help_text='نام تگ را وارد کنید')
    slug = models.SlugField(max_length=50, unique=True, blank=True, verbose_name='اسلاگ', help_text='این گزینه به صورت اتوماتیک پر می‌شود')
    description = models.TextField(blank=True, null=True, verbose_name='توضیحات', help_text='توضیحات اختیاری')
    is_active = models.BooleanField(default=True, verbose_name='فعال', help_text='آیا این تگ فعال باشد؟')
    created_at = models.DateTimeField(auto_now_add=True)
    update_at = models.DateTimeField(auto_now=True)


    def __str__(self):
        return self.name
    
    class Meta:
        ordering = ['name']
        indexes = [
            models.Index(fields=['name']),
            models.Index(fields = ['slug'])
        ]
        verbose_name='تگ'
        verbose_name_plural = 'تگ ها'
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse('blog:tag_detail', kwargs={'slug': self.slug})
    
    def post_count(self):
        return self.posts.count()