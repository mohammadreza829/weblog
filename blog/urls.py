from django.urls import path
from . import views

app_name = "blog"

urlpatterns = [
    path("", views.post_list, name="post-list"),
    path("post/<int:id>/<str:slug>/", views.post_detail, name="post-detail"),
    path("category/<slug:slug>/", views.category_posts, name="category-posts"),
    path("tag/<slug:slug>/", views.tag_posts, name="tag-posts"),
    path("search", views.post_search, name="post-search"),
    path("popular/", views.popular_posts, name="popular-posts"),
    path("recent/", views.recent_posts, name="recent-posts"),
    path(
        "archive/<int:year>/",
        views.posts_archives_by_year,
        name="posts-archives-by-year",
    ),
    path(
        "archive/<int:year>/<int:month>/",
        views.posts_archives_by_month,
        name="posts-archives-by-month",
    ),
]
