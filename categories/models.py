from django.db import models
from django.urls import reverse
from django.utils.text import slugify


class Category(models.Model):
    name = models.CharField(
        max_length=200,
        verbose_name="نام دسته بندی",
        help_text="نام دسته بندی را وارد کنید",
    )
    slug = models.SlugField(
        max_length=200,
        unique=True,
        blank=True,
        verbose_name="اسلاگ",
        help_text="این گزینه بصورت اتوماتیک ساخته میشود و نیازی به وارد کردن آن نیست",
    )

    description = models.TextField(
        blank=True,
        null=True,
        verbose_name="توضیحات",
        help_text="توضیحات اختیاری",
    )

    parent = models.ForeignKey(
        "self",
        blank=True,
        null=True,
        related_name="children",
        on_delete=models.CASCADE,
        verbose_name="دسته بندی والد",
        help_text="دسته بندی والد را انتخاب کنید",
    )
    
    is_active = models.BooleanField(
        default=True,
        verbose_name="فعال",
        help_text="آیا این دسته بندی فعال است؟",
    )
    
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="تاریخ ایجاد",
    )    
    class Meta:
        ordering = ["name"]
        indexes = [
            models.Index(fields=["name"]),
            models.Index(fields=["slug"]),
        ]

    def get_absolute_url(self):
        return reverse("categories:category_detail", kwargs={"slug": self.slug})

    def save(self , *args , **kwargs):
        """
        با این متد، اگر اسلاگ خالی باشد، بصورت اتوماتیک از روی نام ساخته میشود
        """
        if not self.slug:
            self.slug = slugify(self.name, allow_unicode=True)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name
