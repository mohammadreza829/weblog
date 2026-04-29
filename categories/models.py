from django.db import models
from django.urls import reverse
from django.utils.text import slugify


class ActiveManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(is_active=True)


class Category(models.Model):
    name = models.CharField(max_length=100, verbose_name="نام دسته بندی",
                            help_text="نام دسته بندی را در اینجا وارد کنید")

    slug = models.SlugField(max_length=100, unique=True, blank=True,
                            verbose_name="اسلاگ", help_text="این گزینه به صورت اتومات پر می شود")

    description = models.TextField(
        blank=True, null=True, verbose_name="توضیحات", help_text="توضیحات اختیاری")

    parent = models.ForeignKey(
        'self', null=True, blank=True, on_delete=models.CASCADE, related_name='children')

    is_active = models.BooleanField(
        default=True, verbose_name="فعال", help_text="آیا این دسته فعال باشد؟")

    created_at = models.DateTimeField(
        auto_now_add=True, verbose_name="تاریخ ایجاد")

    update_at = models.DateTimeField(
        auto_now=True, verbose_name="تاریخ ویرایش")

    def __str__(self):
        return f"{self.name}"

    objects = models.Manager()
    active = ActiveManager()

    class Meta:
        ordering = ["name"]
        indexes = [
            models.Index(fields=["name"]),
            models.Index(fields=["slug"])
        ]

    def save(self, *args, **kwargs):
        """
        با این متد اسلاگ را از روی نام می سازیم
        """
        if not self.slug:
            self.slug = slugify(self.name, allow_unicode=True)

        super().save(*args, **kwargs)

    def get_absolute_urls(self):
        return reverse("categories:category_detail", kwargs={"slug": self.slug})

    @property
    def is_root(self):
        return self.parent is None
