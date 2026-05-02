from django.db import models
from django.contrib.auth.models import User
from django.dispatch import receiver
from django.urls import reverse


class Profile(models.Model):
    GENDER_CHOICES = (("male", "مرد"), ("female", "زن"), ("other", "غیره"))

    user = models.OneToOneField(
        User, on_delete=models.CASCADE, related_name="profile", verbose_name="کاربر"
    )

    bio = models.TextField(blank=True, null=True, verbose_name="بیوگرافی")

    avatar = models.ImageField(
        upload_to="accounts/avatars/%Y/%m/%d/",
        blank=True,
        null=True,
        verbose_name="تصویر پروفایل",
        help_text="تصویر نمایه شما",
    )

    cover_image = models.ImageField(
        upload_to="accounts/covers/%Y/%m/%d/",
        blank=True,
        null=True,
        verbose_name="تصویر پوشش",
        help_text="تصویر پوشش پروفایل",
    )

    gender = models.CharField(
        max_length=10,
        choices=GENDER_CHOICES,
        default="other",
        verbose_name="جنسیت",
        blank=True,
        null=True,
    )

    birth_date = models.DateField(
        blank=True, null=True, verbose_name="تاریخ تولد", help_text="تاریخ تولد شما"
    )

    # Tasks

    phone = models.CharField(
        blank=True,
        null=True,
        max_length=15,
        verbose_name="شماره همراه",
        help_text="شماره همراه شما",
    )

    website = models.URLField(
        blank=True, null=True, verbose_name="وب سایت", help_text="آدرس وب سایت شخصی شما"
    )

    location = models.CharField(
        max_length=100,
        blank=True,
        null=True,
        verbose_name="محل سکونت",
        help_text="شهر یا کشور شما",
    )

    # social media

    twitter = models.CharField(
        max_length=100,
        blank=True,
        null=True,
        verbose_name="توییتر",
        help_text="نام کاربری توییتر (بدون @)",
    )

    instagram = models.CharField(
        blank=True,
        null=True,
        max_length=100,
        verbose_name=" اینستاگرام",
        help_text="نام کاربری اینستاگرام",
    )

    linkedin = models.CharField(
        blank=True,
        null=True,
        max_length=100,
        verbose_name=" لینکدین",
        help_text="نام کاربری لینکدین",
    )

    github = models.CharField(
        blank=True,
        null=True,
        max_length=50,
        verbose_name=" گیت هاب",
        help_text="نام کاربری گیت هاب",
    )

    # telegram_id = models.CharField(
    #     blank=True, null=True, max_length=50, verbose_name="شناسه تلگرام")

    # email = models.CharField(blank=True, null=True,
    #                          max_length=50, verbose_name="ایمیل")

    # date time fields

    joined_date = models.DateTimeField(auto_now_add=True, verbose_name="تاریخ عضویت")

    last_seen = models.DateTimeField(auto_now_add=True, verbose_name="آخرین بازدید")

    # field haye amari

    posts_count = models.PositiveIntegerField(
        verbose_name="تعداد مقالات", default=0, help_text="تعداد مقالات منتشر شده"
    )

    comments_count = models.PositiveIntegerField(
        verbose_name="تعداد نظرات", default=0, help_text="تعداد نظرات منتشر شده"
    )

    class Meta:
        verbose_name = "پروفایل"
        verbose_name_plural = "پروفایل ها"
        ordering = ["-joined_date"]
        indexes = [
            models.Index(fields=["user"]),
        ]

    def __str__(self):
        return f"پروفایل {self.user.username}"

    def get_absolute_url(self):
        return reverse("accounts:profile", kwargs={"username": self.user.username})

    def get_full_name(self):
        return self.user.get_full_name() or self.user.username

    def get_age(self):
        if self.birth_date:
            from datetime import date

            today = date.today()
            return (
                today.year
                - self.birth_date.year
                - (
                    (today.month, today.day)
                    < (self.birth_date.month, self.birth_date.day)
                )
            )
        return None

    def is_birthday(self):
        if self.birth_date:
            from datetime import date

            today = date.today()
            return (
                today.month == self.birth_date.month
                and today.day == self.birth_date.day
            ) 
        return False

    def get_avatar_url(self):
        if self.avatar:
            return self.avatar.url
        return "/static/images/default-avatar.png"

    def get_cover_url(self):
        if self.cover_image:
            return self.cover_image.url
        return "/static/images/default-cover.jpg"

    def update_stats(self):
        """به روزرسانی آمار های پروفایل"""
        from blog.models import Post

        # from comments.models import Comment

        # تعداد مقالات منتشر شده
        self.posts_count = Post.objects.filter(
            author=self.user, status="published"
        ).count()

        # تعداد نظرات فعال
        self.comments_count = 0
        # self.comments_count = Comment.objects.filter(
        #     author=self.user,
        #     is_active=True
        # ).count()

        self.save(update_fields=["posts_count", "comments_count"])


# # signal : برای ایجاد خودکار پروفایل هنگام ثبت نام کاربر جدید
# @receiver(post_save, sender=User)
# def create_user_profile(sender, instance, created, **kwargs):
#     if created:
#         Profile.objects.create(user=instance)

# @receiver(post_save, sender=User)
# def save_user_profile(sender, instance, **kwargs):
#     if hasattr(instance, 'profile'):
#         instance.profile.save()
