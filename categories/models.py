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
    
    description = models.TextField(blank=True,null=True ,verbose_name="توضیحات", help_text="توضیحات دسته بندی را وارد کنید")

    class Meta:
        ordering = ("name",)
        verbose_name = "category"
        verbose_name_plural = "categories"

    def get_absolute_url(self):
        return reverse("category_list", args=[self.slug])

    def __str__(self):
        return self.name
