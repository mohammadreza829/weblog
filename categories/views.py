from django.shortcuts import render
from .models import Post, Tag
from categories.models import Category
from django.db.models import Count
from django.utils import timezone


def post_list(request):
    posts = Post.objects.filter(is_published=True).order_by("-published_at")
    popular_categories = (
        Category.objects.filter(is_active=True, post__is_published=True)
        .annotate(num_posts=Count("post"))
        .order_by("-num_posts")[:5]
    )
    popular_tags = (
        Tag.objects.filter(is_active=True, post__is_published=True)
        .annotate(num_posts=Count("post"))
        .order_by("-num_posts")[:5]
    )
    context = {
        "posts": posts,
        "popular_categories": popular_categories,
        "popular_tags": popular_tags,
    }
    return render(request, "", context)


def post_detail(request, slug):
    posts = Post.objects.get(slug=slug, is_published=True)
    context = {"posts": posts}
    return render(request, "", context)


def category_posts(request, slug):
    category = Category.objects.get(slug=slug, is_active=True)
    posts = Post.objects.filter(category=category, is_published=True).order_by(
        "-published_at"
    )
    context = {"category": category, "posts": posts}
    return render(request, "", context)


def tag_posts(request, slug):
    tag = Tag.objects.get(slug=slug, is_active=True)
    posts = Post.objects.filter(tag=tag, is_published=True).order_by("-published_at")
    context = {"tag": tag, "posts": posts}
    return render(request, "", context)


def post_search(request):
    query = request.GET.get("q").strip()
    posts = Post.objects.filter(content__icontains=query, is_published=True).order_by(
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
    posts = Post.objects.filter(is_published=True).order_by("-view_count")[:10]
    context = {"posts": posts}
    return render(request, "", context)


def recent_posts(request):
    seven_days_ago = timezone.now()
    posts = Post.objects.filter(is_published=True, published_at__gte=seven_days_ago)
    context = {"posts": posts}
    return render(request, "", context)
