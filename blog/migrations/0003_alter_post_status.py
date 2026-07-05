# 🔹 مایگریشن جدید: افزودن وضعیت 'pending' (در انتظار بررسی) به پست‌ها
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("blog", "0002_alter_post_options_alter_tag_options_and_more"),
    ]

    operations = [
        migrations.AlterField(
            model_name="post",
            name="status",
            field=models.CharField(
                choices=[
                    ("draft", "پیش نویس"),
                    ("pending", "در انتظار بررسی"),
                    ("published", "منتشر شده"),
                    ("rejected", "رد شده"),
                ],
                default="draft",
                max_length=10,
                verbose_name="وضعیت",
            ),
        ),
    ]
