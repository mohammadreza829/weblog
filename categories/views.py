from django.shortcuts import get_object_or_404, render
from .models import Category


def category_list(request):
    categories = Category.objects.filter(is_active=True)
    context = {"categories": categories}
    return render(request, "categories/category_list.html", context)


def category_detail(request, slug):
    category = get_object_or_404(Category, slug=slug, is_active=True)
    subcategories = category.children.filter(is_active=True)
    context = {"category": category, "subcategories": subcategories}
    return render(request, "categories/category_detail.html", context)


def root_category(request):
    categories = Category.objects.filter(is_active=True, parent__isnull=True)
    context = {"categories": categories}
    return render(request, "categories/root_categories.html", context)
