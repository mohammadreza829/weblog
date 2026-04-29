from django.contrib import admin
from .models import Category


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = [
        "name",
        "slug",
        "parent",
        "is_active",
        "created_at",
        "update_at",
    ]

    list_filter = [
        "is_active",
        "parent",
    ]

    list_editable = [
        "is_active"
    ]

    
