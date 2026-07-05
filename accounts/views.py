# 🔹 باگ‌فیکسهای این فایل:
# 1. ویوهای تکراری approve_post/reject_post که به namespace ناموجود 'dashboard' ریدایرکت می‌کردند حذف شدند
# 2. ریدایرکت‌های redirect('accounts:profile', username=...) خطا می‌دادند چون مسیر profile پارامتر ندارد (اصلاح به profile_detail)
# 3. تغییر رمز عبور از update_session_auth_hash استفاده می‌کند تا نشست کاربر حفظ شود
# 4. پارامتر next در فرم لاگین از POST هم خوانده می‌شود
# 5. اعلان‌ها پس از مشاهده خوانده‌شده علامت می‌خورند
# 6. printهای دیباگ حذف شدند و جستجوی کاربران با Q بهینه شد

from django.contrib import messages
from django.contrib.auth import login, logout, update_session_auth_hash
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.models import User
from django.core.paginator import Paginator
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from django.utils.http import url_has_allowed_host_and_scheme

from blog.models import Post
from comments.models import Comment

from .forms import (
    CustomPasswordChangeForm,
    ProfileUpdateForm,
    UserRegistrationForm,
    UserUpdateForm,
)


def register(request):
    """ثبت‌نام کاربر جدید"""
    if request.user.is_authenticated:
        messages.info(request, 'شما قبلاً وارد شده‌اید.')
        return redirect('blog:index')

    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, f'حساب کاربری {user.username} با موفقیت ایجاد شد!')
            return redirect('blog:index')
    else:
        form = UserRegistrationForm()

    return render(request, 'accounts/register.html', {'form': form})


def user_login(request):
    """ورود کاربر"""
    if request.user.is_authenticated:
        return redirect('blog:index')

    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f'خوش آمدید {user.username}!')
            # 🔹 باگ‌فیکس: next هم از POST و هم از GET خوانده می‌شود و اعتبارسنجی می‌شود
            next_url = request.POST.get('next') or request.GET.get('next')
            if next_url and url_has_allowed_host_and_scheme(next_url, allowed_hosts={request.get_host()}):
                return redirect(next_url)
            return redirect('blog:index')
        else:
            messages.error(request, 'نام کاربری یا رمز عبور اشتباه است.')
    else:
        form = AuthenticationForm()

    return render(request, 'accounts/login.html', {'form': form})


@login_required
def user_logout(request):
    """خروج کاربر"""
    logout(request)
    messages.success(request, 'شما با موفقیت خارج شدید.')
    return redirect('blog:index')


def profile(request, username=None):
    """نمایش پروفایل کاربر"""
    if username:
        user = get_object_or_404(User, username=username, is_active=True)
    else:
        if not request.user.is_authenticated:
            messages.error(request, 'لطفاً ابتدا وارد شوید.')
            return redirect('accounts:login')
        user = request.user

    if hasattr(user, 'profile'):
        user.profile.update_stats()

    is_owner = request.user.is_authenticated and request.user == user

    posts = Post.objects.filter(author=user, is_deleted=False).select_related('category')
    if not is_owner and not (request.user.is_authenticated and request.user.is_staff):
        posts = posts.filter(status='published')
    posts = posts.order_by('-published_at')[:10]

    context = {
        'user_profile': user,
        'posts': posts,
        'is_owner': is_owner,
    }
    return render(request, 'accounts/profile.html', context)


@login_required
def edit_profile(request):
    """ویرایش پروفایل"""
    if request.method == 'POST':
        user_form = UserUpdateForm(request.POST, instance=request.user)
        profile_form = ProfileUpdateForm(request.POST, request.FILES, instance=request.user.profile)
        if user_form.is_valid() and profile_form.is_valid():
            user_form.save()
            profile_form.save()
            messages.success(request, 'پروفایل شما با موفقیت به‌روزرسانی شد.')
            # 🔹 باگ‌فیکس: مسیر درست پروفایل با پارامتر username
            return redirect('accounts:profile_detail', username=request.user.username)
    else:
        user_form = UserUpdateForm(instance=request.user)
        profile_form = ProfileUpdateForm(instance=request.user.profile)

    return render(request, 'accounts/edit_profile.html', {
        'user_form': user_form,
        'profile_form': profile_form,
    })


@login_required
def change_password(request):
    """تغییر رمز عبور"""
    if request.method == 'POST':
        form = CustomPasswordChangeForm(request.user, request.POST)
        if form.is_valid():
            user = form.save()
            # 🔹 باگ‌فیکس: حفظ نشست کاربر بعد از تغییر رمز
            update_session_auth_hash(request, user)
            messages.success(request, 'رمز عبور شما با موفقیت تغییر کرد.')
            return redirect('accounts:profile_detail', username=request.user.username)
    else:
        form = CustomPasswordChangeForm(request.user)

    return render(request, 'accounts/change_password.html', {'form': form})


def user_list(request):
    """لیست کاربران با جستجو و صفحه‌بندی"""
    users = User.objects.filter(is_active=True).select_related('profile').order_by('-date_joined')
    query = request.GET.get('q', '').strip()
    if query:
        users = users.filter(
            Q(username__icontains=query) |
            Q(first_name__icontains=query) |
            Q(last_name__icontains=query)
        )

    paginator = Paginator(users, 12)
    page_obj = paginator.get_page(request.GET.get('page'))

    return render(request, 'accounts/user_list.html', {
        'page_obj': page_obj,
        'query': query,
    })


def user_detail(request, username):
    """جزئیات کاربر"""
    user_obj = get_object_or_404(User, username=username, is_active=True)
    posts = Post.objects.filter(author=user_obj, status='published', is_deleted=False).select_related('category').order_by('-published_at')
    comments = Comment.objects.filter(author=user_obj, active=True).select_related('post').order_by('-created_at')[:10]

    context = {
        'user_obj': user_obj,
        'posts': posts,
        'comments': comments,
    }
    return render(request, 'accounts/user_detail.html', context)


@login_required
def notifications(request):
    """لیست اعلان‌های کاربر"""
    notes = list(request.user.notifications.order_by('-created_at')[:50])
    # 🔹 بعد از نمایش، اعلان‌ها خوانده‌شده علامت می‌خورند
    request.user.notifications.filter(is_read=False).update(is_read=True)
    return render(request, 'accounts/notifications.html', {'notes': notes})
