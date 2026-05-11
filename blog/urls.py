from django.urls import path
from . import views

app_name = "blog"

urlpatterns = [
    path("", views.index, name="index"),
    path("posts/", views.post_list, name="post_list"),
    path("post/<slug:slug>/", views.post_detail, name="post_detail"),
    
    # دسته‌بندی‌ها و تگ‌ها
    path("category/<slug:slug>/", views.category_posts, name="category_posts"),
    path("tag/<slug:slug>/", views.tag_posts, name="tag_posts"),
    
    # جستجو و آرشیو
    path("search/", views.post_search, name="post_search"),
    path("archive/<int:year>/", views.posts_archives_by_year, name="posts_archive"),
    
    # پست‌های محبوب و اخیر
    path("popular/", views.popular_posts, name="popular_posts"),
    path("recent/", views.recent_posts, name="recent_posts"),
]
