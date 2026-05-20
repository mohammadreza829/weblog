from django import template
from blog.models import Post , Tag
from comments.models import Comment


register = template.Library()

@register.simple_tag()
def total_posts():
    return Post.objects.filter(status = 'published').count()


@register.simple_tag()
def total_comments():
    return Comment.objects.filter(active=True).count()


@register.inclusion_tag("blog/post/latest_posts.html")
def latest_posts():
    posts = Post.objects.filter(status = 'published').order_by("published_at")[:5]
    return {'latest_posts' : posts}