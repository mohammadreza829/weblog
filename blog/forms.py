from django import forms
from .models import Post, Tag


class PostForm(forms.ModelForm):
    """فرم ایجاد و ویرایش پست

    🔹 باگ‌فیکس: فیلد status از فرم حذف شد تا کاربر عادی نتواند پست خود را
    بدون تایید مدیر مستقیماً منتشر کند. وضعیت پست در ویو تعیین می‌شود.
    """
    class Meta:
        model = Post
        fields = ['title', 'content', 'excerpt', 'category', 'tags', 'featured_image']
        widgets = {
            'title': forms.TextInput(attrs={'placeholder': 'عنوان پست…'}),
            'content': forms.Textarea(attrs={'rows': 12, 'placeholder': 'متن پست را اینجا بنویسید…'}),
            'excerpt': forms.Textarea(attrs={'rows': 3, 'placeholder': 'خلاصه‌ای کوتاه از پست (اختیاری)'}),
        }


class TagForm(forms.ModelForm):
    """فرم ایجاد و ویرایش تگ"""
    class Meta:
        model = Tag
        fields = ['name', 'description', 'color', 'icon', 'is_active']


class PostSearchForm(forms.Form):
    """فرم جستجوی پست‌ها"""
    query = forms.CharField(
        max_length=255,
        required=False,
        label='عبارت جستجو',
        widget=forms.TextInput(attrs={
            'placeholder': 'جستجو در پست‌ها…',
            'type': 'search',
        })
    )
