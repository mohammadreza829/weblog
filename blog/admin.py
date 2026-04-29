from django.contrib import admin
from .models import Post, Tag


class PostAdmin(admin.ModelAdmin):
    list_display = [
        'title',
        'slug',
        'status',
        'created_at',
        'published_at',
        'category',
        'view_count',
    ]

    list_filter = [
        'status',
        'author',
        'category',
    ]

    list_editable = [
        'status',
        'category'
    ]

    ordering = ('-view_count',)

    prepopulated_fields = {"slug": ("title",)}


class TagAdmin(admin.ModelAdmin):
    list_display = [
        'name',
        'slug',
        'is_active',
        'created_at',
        'update_at',
    ]

    list_filter = [
        'is_active'
    ]

    list_editable = [
        'is_active'
    ]


admin.site.register(Post, PostAdmin)
admin.site.register(Tag, TagAdmin)
