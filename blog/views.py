# 🔹 باگ‌فیکسهای این فایل:
# 1. import اشتباه `from pyexpat.errors import messages` حذف و با django.contrib.messages جایگزین شد
# 2. وضعیت 'pending' در مدل وجود نداشت ولی در ویوها استفاده می‌شد (به مدل اضافه شد)
# 3. جستجو با TrigramSimilarity بدون فعال‌بودن pg_trgm خطا می‌داد و مرتب‌سازی آن برعکس بود
# 4. شمارش تیکت‌ها در داشبورد با وضعیت‌های ناموجود ('open'/'closed') انجام می‌شد
# 5. پست‌های حذف‌شده (is_deleted) در لیست‌ها فیلتر نمی‌شدند
# 6. شمارنده بازدید (views_count) هیچ‌وقت زیاد نمی‌شد
# 7. رد کردن پست به جای وضعیت 'rejected' آن را 'draft' می‌کرد و به نویسنده اطلاع نمی‌داد
# 8. کاربر می‌توانست پست خود را مستقیماً منتشر کند (حالا برای بررسی ارسال می‌شود)

from django.contrib import messages
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.core.paginator import Paginator
from django.db.models import F, Q
from django.http import Http404, HttpResponseForbidden
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone

from accounts.models import Notification
from categories.models import Category
from comments.forms import CommentForm
from comments.models import Comment
from ticket.models import Ticket

from .forms import PostForm, PostSearchForm
from .models import Post, Tag


def _published_posts():
    """کوئری‌ست پایه‌ی پست‌های قابل نمایش"""
    return Post.objects.filter(status='published', is_deleted=False)


def index(request):
    """صفحه اصلی وبلاگ"""
    context = {
        'latest_posts': _published_posts().select_related('author', 'category').order_by('-published_at')[:6],
        'top_posts': _published_posts().select_related('author', 'category').order_by('-views_count')[:4],
        'home_categories': Category.objects.filter(is_active=True, parent__isnull=True)[:6],
    }
    return render(request, 'blog/index.html', context)


def post_list(request):
    """لیست همه پست‌های منتشر شده"""
    posts_qs = _published_posts().select_related('author', 'category').prefetch_related('tags').order_by('-published_at')
    paginator = Paginator(posts_qs, 6)
    page = request.GET.get('page')
    posts = paginator.get_page(page)

    context = {
        'posts': posts,
        'page_obj': posts,
    }
    return render(request, 'blog/post_list.html', context)


def post_detail(request, slug):
    """جزئیات پست + دیدگاه‌ها + پست‌های مرتبط"""
    post = get_object_or_404(
        Post.objects.select_related('author', 'category').prefetch_related('tags'),
        slug=slug, is_deleted=False,
    )

    is_owner_or_staff = request.user.is_authenticated and (
        request.user == post.author or request.user.is_staff
    )

    if post.status != 'published':
        # فقط نویسنده یا ادمین می‌تواند پیش‌نمایش ببیند
        if not is_owner_or_staff:
            raise Http404('پست پیدا نشد')
    else:
        # 🔹 افزایش اتمیک شمارنده بازدید
        Post.objects.filter(pk=post.pk).update(views_count=F('views_count') + 1)
        post.views_count += 1

    comments = post.comments.filter(active=True).select_related('author').order_by('created_at')

    context = {
        'post': post,
        'comments': comments,
        'form': CommentForm(),
        'related_posts': post.get_related_posts(),
        'is_owner_or_staff': is_owner_or_staff,
    }
    return render(request, 'blog/post_detail.html', context)


def category_posts(request, slug):
    """پست‌های یک دسته‌بندی"""
    category = get_object_or_404(Category, slug=slug, is_active=True)
    posts_qs = _published_posts().filter(category=category).select_related('author', 'category').order_by('-published_at')

    paginator = Paginator(posts_qs, 6)
    posts = paginator.get_page(request.GET.get('page'))

    context = {'category': category, 'posts': posts, 'page_obj': posts}
    return render(request, 'blog/category_posts.html', context)


def tag_posts(request, slug):
    """پست‌های یک برچسب"""
    tag = get_object_or_404(Tag, slug=slug, is_active=True)
    posts_qs = _published_posts().filter(tags=tag).select_related('author', 'category').order_by('-published_at')

    paginator = Paginator(posts_qs, 6)
    posts = paginator.get_page(request.GET.get('page'))

    context = {'tag': tag, 'posts': posts, 'page_obj': posts}
    return render(request, 'blog/tag_posts.html', context)


def post_search(request):
    """جستجوی پست‌ها

    🔹 باگ‌فیکس: نسخه قبلی از TrigramSimilarity استفاده می‌کرد که:
    - بدون فعال بودن extension مربوط به pg_trgm در پایگاه داده خطا می‌داد
    - مرتب‌سازی آن صعودی بود (بدترین نتایج اول!)
    - برای متن فارسی آستانههای نامناسب داشت و نتیجه‌ای برنمی‌گرداند
    """
    form = PostSearchForm(request.GET or None)
    query = None
    results = []

    if form.is_valid():
        query = (form.cleaned_data.get('query') or '').strip()
        if query:
            results_qs = _published_posts().filter(
                Q(title__icontains=query) |
                Q(content__icontains=query) |
                Q(excerpt__icontains=query) |
                Q(tags__name__icontains=query)
            ).select_related('author', 'category').distinct().order_by('-published_at')

            paginator = Paginator(results_qs, 6)
            results = paginator.get_page(request.GET.get('page'))

    context = {
        'form': form,
        'query': query,
        'results': results,
        'page_obj': results or None,
    }
    return render(request, 'blog/post_search.html', context)


def posts_archives_by_year(request, year):
    """آرشیو سالانه پست‌ها"""
    posts_qs = _published_posts().filter(published_at__year=year).select_related('author', 'category').order_by('-published_at')
    paginator = Paginator(posts_qs, 10)
    posts = paginator.get_page(request.GET.get('page'))
    context = {'posts': posts, 'page_obj': posts, 'year': year}
    return render(request, 'blog/posts_archive.html', context)


def popular_posts(request):
    """پست‌های پربازدید"""
    posts = _published_posts().select_related('author', 'category').order_by('-views_count')[:10]
    return render(request, 'blog/popular_posts.html', {'posts': posts})


def recent_posts(request):
    """پست‌های ۷ روز اخیر"""
    seven_days_ago = timezone.now() - timezone.timedelta(days=7)
    posts = _published_posts().filter(published_at__gte=seven_days_ago).select_related('author', 'category').order_by('-published_at')
    return render(request, 'blog/recent_posts.html', {'posts': posts})


@login_required
def post_create(request):
    """ایجاد پست جدید (برای بررسی ادمین ارسال می‌شود)"""
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            # 🔹 کاربران عادی مستقیم منتشر نمی‌کنند؛ ادمین مستقیم منتشر می‌کند
            post.status = 'published' if request.user.is_staff else 'pending'
            post.save()
            form.save_m2m()
            if post.status == 'published':
                messages.success(request, 'پست شما منتشر شد.')
            else:
                messages.success(request, 'پست شما ثبت شد و پس از تایید مدیر منتشر خواهد شد.')
            return redirect('blog:post_detail', slug=post.slug)
    else:
        form = PostForm()

    return render(request, 'blog/post_form.html', {'form': form, 'is_edit': False})


@login_required
def post_edit(request, slug):
    """ویرایش پست"""
    post = get_object_or_404(Post, slug=slug, is_deleted=False)
    # 🔹 نویسنده یا ادمین اجازه ویرایش دارند
    if post.author != request.user and not request.user.is_staff:
        return HttpResponseForbidden('شما اجازه ویرایش این پست را ندارید.')

    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES, instance=post)
        if form.is_valid():
            edited_post = form.save(commit=False)
            edited_post.updated_by = request.user
            if not request.user.is_staff:
                # پس از ویرایش، دوباره نیاز به تایید دارد
                edited_post.status = 'pending'
            edited_post.save()
            form.save_m2m()
            messages.success(request, 'پست با موفقیت ویرایش شد.')
            return redirect('blog:post_detail', slug=edited_post.slug)
    else:
        form = PostForm(instance=post)

    return render(request, 'blog/post_form.html', {'form': form, 'is_edit': True, 'post': post})


@staff_member_required
def dashboard(request):
    """داشبورد مدیریت"""
    stats = {
        'total_posts': Post.objects.filter(is_deleted=False).count(),
        'published_posts': Post.objects.filter(status='published', is_deleted=False).count(),
        'draft_posts': Post.objects.filter(status='draft', is_deleted=False).count(),
        'pending_posts': Post.objects.filter(status='pending', is_deleted=False).count(),
        'rejected_posts': Post.objects.filter(status='rejected', is_deleted=False).count(),

        'total_users': User.objects.count(),
        'total_comments': Comment.objects.count(),
        'pending_comments': Comment.objects.filter(active=False).count(),

        # 🔹 باگ‌فیکس: وضعیت‌های واقعی مدل تیکت استفاده شد
        'total_tickets': Ticket.objects.count(),
        'open_tickets': Ticket.objects.filter(status__in=['new', 'in_progress']).count(),
        'closed_tickets': Ticket.objects.filter(status__in=['answered', 'closed']).count(),
    }

    latest_posts = Post.objects.filter(is_deleted=False).select_related('author').order_by('-created_at')[:5]
    latest_tickets = Ticket.objects.order_by('-created_at')[:5]

    return render(request, 'dashboard/dashboard.html', {
        'stats': stats,
        'latest_posts': latest_posts,
        'latest_tickets': latest_tickets,
    })


@staff_member_required
def pending_posts(request):
    """لیست پست‌های در انتظار تایید"""
    posts = Post.objects.filter(status='pending', is_deleted=False).select_related('author', 'category').order_by('-created_at')
    return render(request, 'dashboard/pending_posts.html', {'posts': posts})


@staff_member_required
def approve_post(request, slug):
    """تایید و انتشار پست"""
    post = get_object_or_404(Post, slug=slug)
    post.status = 'published'
    post.published_at = timezone.now()
    post.save()
    Notification.objects.create(
        user=post.author,
        message=f'پست «{post.title}» تایید و منتشر شد.'
    )
    messages.success(request, 'پست با موفقیت منتشر شد.')
    return redirect('blog:pending_posts')


@staff_member_required
def reject_post(request, slug):
    """رد کردن پست"""
    post = get_object_or_404(Post, slug=slug)
    # 🔹 باگ‌فیکس: وضعیت به 'rejected' تغییر می‌کند نه 'draft'
    post.status = 'rejected'
    post.save()
    Notification.objects.create(
        user=post.author,
        message=f'پست «{post.title}» رد شد. لطفاً پس از اصلاح دوباره ارسال کنید.'
    )
    messages.warning(request, 'پست رد شد و به نویسنده اطلاع داده شد.')
    return redirect('blog:pending_posts')
