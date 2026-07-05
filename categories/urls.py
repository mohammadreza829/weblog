from django.urls import path
from . import views

app_name = "categories"

urlpatterns = [
    path("", views.category_list, name="category_list"),
    # 🔹 باگ‌فیکس: مسیر roots/ باید قبل از مسیر slug بیاید وگرنه هرگز match نمی‌شود
    path("roots/", views.root_category, name="root-category"),
    path("<slug:slug>/", views.category_detail, name="category-detail"),
]
