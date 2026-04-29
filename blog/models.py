from django.db import models
from django.utils.text import slugify
from django.utils import timezone
from datetime import datetime
from django.urls import reverse
from django.contrib.auth.models import User


class Tag(models.Model):
    name = models.CharField(
        max_length=50,
        unique=True,
        verbose_name="نام تگ",
        help_text="نام تگ را وارد کنید",
    )
    slug = models.SlugField(
        max_length=50,
        unique=True,
        blank=True,
        verbose_name="اسلاگ",
        help_text="این گزینه به صورت اتومات پر می شود",
    )
    description = models.TextField(
        blank=True, null=True, verbose_name="توضیحات", help_text="توضیحات اختیاری"
    )
    is_active = models.BooleanField(
        default=True, verbose_name="فعال", help_text="آیا این تگ فعال باشد؟"
    )
    created_at = models.DateTimeField(auto_now_add=True)
    update_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

    class Meta:
        ordering = ["name"]
        indexes = [models.Index(fields=["name"]), models.Index(fields=["slug"])]
        verbose_name = "تگ"
        verbose_name_plural = "تگ ها"

    def save(self, *args, **kwargs):
        """با این متد اسلاگ را از روی نام می سازیم"""
        if not self.slug:
            self.slug = slugify(self.name, allow_unicode=True)
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse("blog:tag_detail", kwargs={"slug": self.slug})

    def post_count(self):
        return self.posts.count()


class Post(models.Model):
    status_choices = (
        ("draft", "پیش نویس"),
        ("published", "منتشر شده"),
        ("rejected", "رد شده"),
    )
    title = models.CharField(
        max_length=200, verbose_name="عنوان", help_text="عنوان پست را وارد کنید"
    )
    slug = models.SlugField(
        max_length=200,
        unique=True,
        blank=True,
        verbose_name="اسلاگ",
        help_text="این گزینه به صورت اتومات پر می شود",
    )
    content = models.TextField(verbose_name="محتوا", help_text="محتوا را وارد کنید")
    published_at = models.DateTimeField(
        default=timezone.now, verbose_name="تاریخ انتشار"
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="تاریخ ایجاد")
    tags = models.ManyToManyField(Tag, related_name="posts", blank=True)
    status = models.CharField(
        max_length=10, choices=status_choices, default="draft", verbose_name="وضعیت"
    )
    excerpt = models.TextField(
        blank=True, null=True, verbose_name="خلاصه", help_text="خلاصه را وارد کنید"
    )
    author = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name="posts", verbose_name="نویسنده"
    )
    category = models.ForeignKey(
        "categories.Category",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="posts",
        verbose_name="دسته بندی",
    )
    featured_image = models.ImageField(
        upload_to="blog/images/%Y/%m/%d/",
        blank=True,
        null=True,
        verbose_name="تصویر شاخص",
    )
    view_count = models.PositiveIntegerField(default=0, verbose_name="تعداد بازدید")

    def __str__(self):
        return self.title

    class Meta:
        ordering = ["-published_at"]
        indexes = [models.Index(fields=["title"]), models.Index(fields=["slug"])]
        verbose_name = "پست"
        verbose_name_plural = "پست ها"

    def save(self, *args, **kwargs):
        if not self.slug:
            slug = slugify(self.title)
            if not slug:
                slug = f"post-{int(datetime.now().timestamp())}"
            self.slug = slug

        super().save(*args, **kwargs)


    def get_absolute_url(self):
        return reverse("blog:post-detail", kwargs={"id": self.id, "slug": self.slug})

    def is_draft(self):
        return self.status == "draft"

    def is_published(self):
        return self.status == "published"

    def is_rejected(self):
        return self.status == "rejected"

    def get_reading_time(self):
        words = len(self.content.split())
        return max(1, words // 200)

    def comment_count(self):
        pass

    def get_related_posts(self):
        pass
