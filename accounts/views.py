from django.contrib import messages


from django.shortcuts import render, redirect, get_object_or_404
# from django.contrib.auth import login, logout, authenticate
# from django.contrib.auth.decorators import login_required
# from django.contrib import messages
from django.contrib.auth.models import User
from .models import Profile
# from .forms import (
#     UserRegistrationForm,
#     UserUpdateForm,
#     ProfileUpdateForm,
#     CustomPasswordChangeForm
# )
from blog.models import Post


def profile(request, username=None):
    """ویو نمایش پروفایل کاربر"""
    if username:
        user = get_object_or_404(User, username=username)
    else:
        if request.user.is_authenticated:
            user = request.user
        else:
            messages.error(request, 'لطفا ابتدا وارد شوید')

    # به روز رسانی آمار پروفایل
    if hasattr(user, 'profile'):
        user.profile.update_stats()

    # مقالات کاربر
    posts = Post.objects.filter(
        author=user,
        status='published'
    )[:10]

    # آیا پروفایل متعلق به کاربر فعلی است؟
    is_owner = request.user.is_authenticated and request.user == user

    context = {
        'user_profile': user,
        'posts': posts,
        'is_owner': is_owner,
        'page_title': f'پروفایل {user.username}'
    }

    return render(request, 'accounts/profile.html', context)


def user_list(request):
    """نمایش لیست همه کاربران"""
    users = User.objects.filter(is_active=True)

    context = {
        'users': users,
        'page_title': 'لیست کاربران'
    }

    return render(request, 'accounts/user_list.html', context)
