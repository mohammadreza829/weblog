from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from blog.models import Post
from .forms import CommentForm


@require_POST
def post_comment(request, slug):
    """ثبت دیدگاه برای یک پست

    🔹 باگ‌فیکس:
    - برای کاربر لاگین‌شده، فیلد author ست می‌شود و نام/ایمیل از حساب کاربری پر می‌شود
    - پیام مناسب برای دیدگاه در انتظار تایید نمایش داده می‌شود
    """
    post = get_object_or_404(Post, status='published', is_deleted=False, slug=slug)
    form = CommentForm(request.POST)

    if request.user.is_authenticated:
        form.fields['name'].required = False
        form.fields['email'].required = False

    if form.is_valid():
        comment = form.save(commit=False)
        comment.post = post
        if request.user.is_authenticated:
            comment.author = request.user
            comment.name = comment.name or request.user.get_full_name() or request.user.username
            comment.email = comment.email or request.user.email
        comment.save()
        messages.success(request, 'دیدگاه شما ثبت شد و پس از تایید نمایش داده خواهد شد.')
        return redirect('blog:post_detail', slug=post.slug)

    # اگر فرم نامعتبر بود، صفحه‌ی فرم با خطاها نمایش داده می‌شود
    context = {'post': post, 'form': form}
    return render(request, 'comments/comment_form.html', context)
