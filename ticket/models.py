from django.db import models


class Ticket(models.Model):
    SUBJECT_CHOICES = (
        ("پیشنهاد", "پیشنهاد"),
        ("انتقاد", "انتقاد"),
        ("درخواست", "درخواست"),
    )

    message = models.TextField(verbose_name="متن پیام")
    name = models.CharField(max_length=50, verbose_name="نام")
    email = models.EmailField(verbose_name="ایمیل")
    mobile = models.CharField(max_length=11, verbose_name="موبایل")
    subject = models.CharField(
        max_length=250, verbose_name="موضوع", choices=SUBJECT_CHOICES
    )

    def __str__(self):
        return self.subject
