from django.shortcuts import render, get_object_or_404
from .models import Category

def category_list(request):
    categories = Category.objects.filter(is_active=True)
    return render(request, '', {
        'categories': categories
    })

def category_detail(request, slug):
    category = get_object_or_404(Category, slug=slug, is_active=True)
    subcategories = category.children.filter(is_active=True)
    return render(request, '', {
        'category': category,
        'subcategories': subcategories
    })

def root_categories(request):
    categories = Category.objects.filter(is_active=True, parent__isnull=True)
    return render(request, '', {
        'categories': categories
    })
