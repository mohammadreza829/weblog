from django.contrib import admin
from .models import Post, Tag
from comments.models import Comment


class CommentInline(admin.TabularInline):
    """نمایش کامنت‌ها داخل صفحه‌ی پست"""

    model = Comment
    extra = 0
    fields = ("name", "email", "body", "active", "created_at")
    readonly_fields = ("created_at", "updated_at")
    show_change_link = True


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "author",
        "status",
        "published_at",
        "views_count",
        "likes",
        "is_deleted",
    )
    list_filter = ("status", "author", "category", "is_deleted", "published_at")
    search_fields = ("title", "content", "author__username")
    prepopulated_fields = {"slug": ("title",)}
    readonly_fields = ("created_at", "updated_at", "reading_time")
    inlines = [CommentInline]
    ordering = ("-published_at",)
    date_hierarchy = "published_at"


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ("name", "slug", "is_active", "created_at")
    list_filter = ("is_active",)
    search_fields = ("name", "slug")
    prepopulated_fields = {"slug": ("name",)}
    readonly_fields = ("created_at", "updated_at")
    ordering = ("name",)
