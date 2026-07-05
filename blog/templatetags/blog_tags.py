from django import template
from django.db.models import Count
from django.utils.html import escape, linebreaks
from django.utils.safestring import mark_safe

from blog.models import Post, Tag
from comments.models import Comment

register = template.Library()


@register.simple_tag()
def total_posts():
    return Post.objects.filter(status='published', is_deleted=False).count()


@register.simple_tag()
def total_comments():
    return Comment.objects.filter(active=True).count()


@register.inclusion_tag('blog/post/latest_posts.html')
def latest_posts(count=5):
    """🔹 باگ‌فیکس: تمپلیت blog/post/latest_posts.html وجود نداشت و این تگ خطا می‌داد (ایجاد شد)"""
    posts = Post.objects.filter(status='published', is_deleted=False).order_by('-published_at')[:count]
    return {'latest_posts': posts}


@register.simple_tag()
def most_popular_tags():
    # 🔹 باگ‌فیکس: نام annotate با متد post_count مدل تداخل داشت
    return (
        Tag.objects.filter(is_active=True)
        .annotate(num_posts=Count('posts'))
        .order_by('-num_posts')[:5]
    )


@register.filter(name='markdown')
def markdown_format(text):
    """🔹 باگ‌فیکس: اگر پکیج markdown نصب نباشد، به جای خطا، متن با linebreaks نمایش داده می‌شود"""
    if not text:
        return ''
    try:
        import markdown as md
        return mark_safe(md.markdown(text, extensions=['extra', 'nl2br']))
    except ImportError:
        return mark_safe(linebreaks(escape(text)))
