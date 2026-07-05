from django.db import models
from django.urls import reverse
from django.utils.text import slugify
from django.utils.crypto import get_random_string

"""مدل دسته‌بندی"""

class Category(models.Model):
    name = models.CharField(
        max_length=100,
        verbose_name='نام دسته',
        help_text='نام دسته بندی را وارد کنید.'
    )
    slug = models.SlugField(
        max_length=100,
        unique=True,
        blank=True,
        verbose_name='اسلاگ',
        help_text='این گزینه به صورت اتومات پر می‌شود'
    )
    description = models.TextField(
        blank=True,
        null=True,
        verbose_name='توضیحات',
        help_text='توضیحات اختیاری'
    )
    parent = models.ForeignKey(
        'self',
        null=True,
        blank=True,
        on_delete=models.CASCADE,
        related_name='children',
        verbose_name='والد'
    )
    is_active = models.BooleanField(default=True, verbose_name='فعال')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='تاریخ ایجاد')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='تاریخ ویرایش')

    # 🔹 فیلدهای جدید
    icon = models.ImageField(
        upload_to='categories/icons/',
        blank=True,
        null=True,
        verbose_name='آیکون',
        help_text='آیکون یا تصویر کوچک برای دسته'
    )
    thumbnail = models.ImageField(
        upload_to='categories/thumbnails/',
        blank=True,
        null=True,
        verbose_name='تصویر کوچک',
        help_text='تصویر کوچک برای نمایش دسته'
    )
    order = models.PositiveIntegerField(
        default=0,
        verbose_name='ترتیب',
        help_text='ترتیب نمایش دسته‌ها'
    )

    class Meta:
        ordering = ['order', 'name']
        indexes = [
            models.Index(fields=['name']),
            models.Index(fields=['slug']),
            models.Index(fields=['parent'])
        ]
        verbose_name = 'دسته'
        verbose_name_plural = 'دسته‌ها'

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name) or "category-" + get_random_string(6).lower()
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse("categories:category-detail", kwargs={"slug": self.slug})

    @property
    def is_root(self):
        return self.parent is None

    def get_children(self):
        """دریافت زیرمجموعه‌های فعال"""
        return self.children.filter(is_active=True)

    def get_level(self):
        """محاسبه عمق دسته در سلسله‌مراتب"""
        level = 0
        parent = self.parent
        while parent:
            level += 1
            parent = parent.parent
        return level
    def get_full_path(self):
        """دریافت مسیر کامل دسته به صورت رشته"""
        path = [self.name]
        parent = self.parent
        while parent:
            path.append(parent.name)
            parent = parent.parent
        return ' > '.join(reversed(path))