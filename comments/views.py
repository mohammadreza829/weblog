from django.shortcuts import get_object_or_404, render
from django.views.decorators.http import require_POST
from blog.models import Post
from .forms import CommentForm


@require_POST
def post_comment(request, slug):
    post = get_object_or_404(Post, status='published', id=slug)
    comment = None
    form = CommentForm(data=require_POST)
    if form.is_valid():
        comment = form.sava(commit=False)
        comment.post = post
        comment.save()
    context = {"form": form, "post": post, "comment": comment}
    
    return render(request, 'forms/comment.html' , context)
