from django.shortcuts import render
from .models import Post, Tag
from categories.models import Category
from django.db.models import Count
from django.utils import timezone
from datetime import timedelta
from django.shortcuts import get_object_or_404
from django.db.models import F
from django.db.models import Count

def post_list(request):
    posts = Post.objects.filter(status="published").order_by("-published_at")

    popular_categories = (
        Category.objects.filter(is_active=True, posts__status="published")
        .annotate(num_posts=Count("posts"))
        .order_by("-num_posts")[:5]
    )

    popular_tags = (
        Tag.objects.filter(is_active=True, posts__status="published")
        .annotate(num_posts=Count("posts"))
        .order_by("-num_posts")[:5]
    )

    context = {
        "posts": posts,
        "popular_categories": popular_categories,
        "popular_tags": popular_tags,
    }

    return render(request, "blog/post_list.html", context)


def post_detail(request, slug):
    post = get_object_or_404(Post, slug=slug, status="published")

    Post.objects.filter(id=post.id).update(view_count=F("view_count") + 1)
    post.refresh_from_db()

    context = {"post": post}
    return render(request, "blog/post_detail.html", context)


def category_posts(request, slug):
    category = Category.objects.get(slug=slug, is_active=True)
    posts = Post.objects.filter(category=category, status="published").order_by(
        "-published_at"
    )
    context = {"category": category, "posts": posts}
    return render(request, "", context)


def tag_posts(request, slug):
    tag = Tag.objects.get(slug=slug, is_active=True)
    posts = Post.objects.filter(tags=tag, status="published").order_by("-published_at")
    context = {"tag": tag, "posts": posts}
    return render(request, "", context)


def post_search(request):
    query = request.GET.get("q", "").strip()
    posts = Post.objects.filter(content__icontains=query, status="published").order_by(
        "-published_at"
    )
    context = {"posts": posts, "query": query}
    return render(request, "", context)


def posts_archives_by_year(request, year):
    posts = Post.objects.filter(published_at__year=year, status="published").order_by(
        "-published_at"
    )
    context = {"posts": posts, "year": year}
    return render(request, "", context)


def posts_archives_by_month(request, year, month):
    posts = Post.objects.filter(
        published_at__year=year, published_at__month=month, status="published"
    ).order_by("-published_at")
    context = {"posts": posts, "year": year, "month": month}
    return render(request, "", context)


def popular_posts(request):
    posts = Post.objects.filter(status="published").order_by('-view_count')[:10]
    context ={"posts": posts}
    return render(request, "" )



def recent_posts(request):
    seven_days_ago = timezone.now() - timedelta(days=7)
    posts = Post.objects.filter(status="published", published_at__gte=seven_days_ago)
    context = {"posts": posts}
    return render(request, "", context)
