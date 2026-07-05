"""
Django settings for blog_project project.
"""

from pathlib import Path

# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent

# SECURITY WARNING: keep the secret key used in production secret!
SECRET_KEY = "django-insecure-j0y7p+4w6m-*$h0xg0ebx3t+q3)+es!-=zf!phgmufyqf90t3o"

# SECURITY WARNING: don't run with debug turned on in production!
DEBUG = True

ALLOWED_HOSTS = []


# Application definition

INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "blog",
    "accounts",
    "categories",
    "comments",
    "ticket",
]

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

ROOT_URLCONF = "blog_project.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [BASE_DIR / "templates"],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.debug",
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
                # 🔹 باگ‌فیکس: کانتکست‌پروسسورهای سفارشی پروژه ثبت نشده بودند
                "blog_project.context_processors.site_stats",
                "blog_project.context_processors.root_categories",
                "blog_project.context_processors.active_tags",
                "blog_project.context_processors.recent_posts",
                "blog_project.context_processors.popular_posts",
                "blog_project.context_processors.user_open_tickets",
                "blog_project.context_processors.user_profile",
            ],
        },
    },
]


WSGI_APPLICATION = "blog_project.wsgi.application"


# Database
# https://docs.djangoproject.com/en/6.0/ref/settings/#databases

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.postgresql",
        "NAME": "blog_db",
        "USER": "blog_admin",
        "PASSWORD": "123456789",
        "HOST": "localhost",
        "PORT": "5432",
    }
}

# Password validation

AUTH_PASSWORD_VALIDATORS = [
    {
        "NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.MinimumLengthValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.CommonPasswordValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.NumericPasswordValidator",
    },
]


# Internationalization
# 🔹 باگ‌فیکس: زبان و منطقه زمانی برای وبلاگ فارسی تنظیم شد

LANGUAGE_CODE = "fa"
TIME_ZONE = "Asia/Tehran"
USE_I18N = True
USE_TZ = True


# Static files (CSS, JavaScript, Images)

STATIC_URL = "/static/"

STATICFILES_DIRS = [
    BASE_DIR / "static",
]

STATIC_ROOT = BASE_DIR / "staticfiles"

# 🔹 باگ‌فیکس: تنظیمات مدیا وجود نداشت (آپلود آواتار و تصویر پست‌ها کار نمی‌کرد)
MEDIA_URL = "/media/"
MEDIA_ROOT = BASE_DIR / "media"

# 🔹 باگ‌فیکس: مسیرهای ورود/خروج برای دکوراتور login_required
LOGIN_URL = "accounts:login"
LOGIN_REDIRECT_URL = "blog:index"
LOGOUT_REDIRECT_URL = "blog:index"

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"
