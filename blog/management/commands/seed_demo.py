"""
دستور مدیریتی seed_demo — پرکردن دیتابیس با داده‌های نمایشی برای تست

اجرا:
    python manage.py seed_demo
    python manage.py seed_demo --posts 100 --users 15
این دستور چندباره قابل اجراست (رکوردهای تکراری نمی‌سازد).
"""
import random
from datetime import timedelta

from django.contrib.auth.models import User
from django.core.management.base import BaseCommand
from django.utils import timezone
from django.utils.text import slugify

from accounts.models import Notification
from blog.models import Post, Tag
from categories.models import Category
from comments.models import Comment
from ticket.models import Ticket, TicketReply


FIRST_NAMES = ['علی', 'سارا', 'رضا', 'مریم', 'محمد', 'زهرا', 'حسین', 'نرگس', 'امیر', 'فاطمه', 'کامران', 'لیلا', 'سعید', 'ندا', 'پویا']
LAST_NAMES = ['رضایی', 'محمدی', 'کریمی', 'حسینی', 'احمدی', 'موسوی', 'جعفری', 'نوروزی', 'عزیزی', 'رستمی']
LOCATIONS = ['تهران', 'اصفهان', 'شیراز', 'مشهد', 'تبریز', 'رشت', 'کرج', 'یزد']
BIOS = [
    'عاشق نوشتن و یادگرفتن چیزهای جدید 🚀',
    'توسعه‌دهنده وب و علاقه‌مند به متن‌باز',
    'طراح رابط کاربری، عاشق مینیمالیسم',
    'نویسنده حوزه فناوری و هوش مصنوعی',
    'کنجکاو همیشگی دنیای داده‌ها 📊',
]

CATEGORIES = {
    'برنامه‌نویسی': ['پایتون', 'جاوااسکریپت', 'جنگو'],
    'طراحی': ['رابط کاربری', 'تجربه کاربری'],
    'هوش مصنوعی': ['یادگیری ماشین'],
    'فناوری': ['گجت و سخت‌افزار'],
    'کسب‌وکار': [],
    'سبک زندگی': [],
}

TAGS = ['پایتون', 'جنگو', 'جاوااسکریپت', 'ریاکت', 'هوش مصنوعی', 'یادگیری ماشین', 'طراحی', 'رابط کاربری', 'داکر', 'لینوکس', 'امنیت', 'پایگاه داده', 'گیت', 'موبایل', 'وب']
TAG_COLORS = ['#d33a2c', '#06b6d4', '#10b981', '#f59e0b', '#ef4444', '#ec4899', '#3b82f6', '#ef4e23']

TITLE_TOPICS = [
    'پایتون', 'جنگو', 'جاوااسکریپت مدرن', 'طراحی رابط کاربری', 'هوش مصنوعی',
    'یادگیری ماشین', 'داکر و کانتینرها', 'امنیت وب', 'پایگاه داده PostgreSQL', 'گیت و گیت‌هاب',
    'توسعه موبایل', 'معماری نرم‌افزار', 'کار تیمی و چابکی', 'فریلنسینگ', 'بهینه‌سازی سرعت سایت',
]
TITLE_PATTERNS = [
    'راهنمای جامع {topic} برای مبتدی‌ها',
    '۱۰ نکته طلایی درباره {topic}',
    'هر آنچه باید درباره {topic} بدانید',
    'آموزش گام به گام {topic}',
    'چرا {topic} آینده را می‌سازد؟',
    'اشتباهات رایج در {topic} و راه حل آن‌ها',
    'تجربه من از کار با {topic}',
    'مقایسه ابزارهای محبوب {topic}',
]

# نگاشت اسلاگ‌های انگلیسی برای نام‌های فارسی (اسلاگ سایت فقط انگلیسی است)
CATEGORY_SLUGS = {
    'برنامه‌نویسی': 'programming',
    'پایتون': 'python',
    'جاوااسکریپت': 'javascript',
    'جنگو': 'django',
    'طراحی': 'design',
    'رابط کاربری': 'ui-design',
    'تجربه کاربری': 'ux-design',
    'هوش مصنوعی': 'artificial-intelligence',
    'یادگیری ماشین': 'machine-learning',
    'فناوری': 'technology',
    'گجت و سخت‌افزار': 'gadgets-hardware',
    'کسب‌وکار': 'business',
    'سبک زندگی': 'lifestyle',
}
TAG_SLUGS = {
    'پایتون': 'python',
    'جنگو': 'django',
    'جاوااسکریپت': 'javascript',
    'ریاکت': 'react',
    'هوش مصنوعی': 'ai',
    'یادگیری ماشین': 'machine-learning',
    'طراحی': 'design',
    'رابط کاربری': 'ui',
    'داکر': 'docker',
    'لینوکس': 'linux',
    'امنیت': 'security',
    'پایگاه داده': 'database',
    'گیت': 'git',
    'موبایل': 'mobile',
    'وب': 'web',
}
TOPIC_SLUGS = {
    'پایتون': 'python',
    'جنگو': 'django',
    'جاوااسکریپت مدرن': 'modern-javascript',
    'طراحی رابط کاربری': 'ui-design',
    'هوش مصنوعی': 'artificial-intelligence',
    'یادگیری ماشین': 'machine-learning',
    'داکر و کانتینرها': 'docker-containers',
    'امنیت وب': 'web-security',
    'پایگاه داده PostgreSQL': 'postgresql',
    'گیت و گیت‌هاب': 'git-github',
    'توسعه موبایل': 'mobile-development',
    'معماری نرم‌افزار': 'software-architecture',
    'کار تیمی و چابکی': 'agile-teamwork',
    'فریلنسینگ': 'freelancing',
    'بهینه‌سازی سرعت سایت': 'website-performance',
}
PATTERN_SLUGS = [
    'complete-guide-to', '10-golden-tips-about', 'everything-about',
    'step-by-step-tutorial', 'why-you-should-learn', 'common-mistakes-in',
    'my-experience-with', 'comparing-tools-for',
]

PARAGRAPHS = [
    'در دنیای امروز که فناوری با سرعت سرسام‌آوری در حال پیشرفت است، یادگیری مهارت‌های جدید بیش از هر زمان دیگری اهمیت دارد. در این مقاله تلاش می‌کنیم نگاهی عمیق و کاربردی به این موضوع داشته باشیم.',
    'شاید برای شما هم پیش آمده باشد که در ابتدای مسیر یادگیری احساس سردرگمی کنید. این کاملاً طبیعی است! مهم این است که قدم به قدم جلو بروید و از تمرین کردن دست نکشید. تجربه نشان داده مداومت مهم‌ترین عامل موفقیت است.',
    'یکی از نکات کلیدی که کمتر به آن پرداخته می‌شود، اهمیت درک مفاهیم پایه است. بسیاری از افراد مستقیم سراغ ابزارها می‌روند، در حالی که بدون فهم درست مبانی، در مسائل پیچیده به مشکل برمی‌خورند.',
    'در ادامه به بررسی چند مثال عملی می‌پردازیم. این مثال‌ها از پروژه‌های واقعی انتخاب شده‌اند تا بتوانید مستقیماً از آن‌ها در کار خود استفاده کنید. پیشنهاد می‌کنیم حتماً کدها را خودتان اجرا کنید.',
    'نکته مهم دیگر، توجه به بهینه‌سازی و کارایی است. راه‌حلی که در مقیاس کوچک خوب کار می‌کند، لزوماً در مقیاس بزرگ جوابگو نیست. بنابراین همیشه باید به فکر مقیاس‌پذیری باشید.',
    'جمع‌بندی: مسیر یادگیری هیچ‌وقت تمام نمی‌شود، اما با نقشه راه درست می‌توانید سریع‌تر به نتیجه برسید. اگر تجربه‌ای در این زمینه دارید، خوشحال می‌شویم در بخش دیدگاه‌ها با ما به اشتراک بگذارید.',
]

COMMENTS = [
    'مقاله فوق‌العاده‌ای بود، ممنون از زحمتتون! 🙏',
    'خیلی کاربردی بود. لطفاً قسمت دوم رو هم بنویسید.',
    'من با بخش سوم مشکل دارم، میشه بیشتر توضیح بدید؟',
    'مدت‌ها دنبال همچین آموزشی بودم. دمتون گرم 👌',
    'به نظرم می‌تونستید به ابزارهای جدیدتر هم اشاره کنید.',
    'عالی بود، به اشتراک گذاشتم با دوستام.',
    'توضیحات خیلی روان و قابل فهم بود. مرسی ❤️',
    'یه سوال: این روش برای پروژه‌های بزرگ هم جواب می‌ده؟',
]

TICKETS = [
    ('مشکل در بارگذاری تصویر پروفایل', 'سلام، هر بار که می‌خوام عکس پروفایلم رو عوض کنم خطا می‌گیرم. لطفاً بررسی کنید.'),
    ('درخواست امکان ذخیره پیش‌نویس', 'امکانی برای ذخیره خودکار پیش‌نویس مقاله اضافه کنید لطفاً. چند بار متنم پریده!'),
    ('سوال درباره قوانین انتشار مقاله', 'آیا می‌تونم مقالاتی که قبلاً در وبلاگ شخصیم منتشر کردم رو اینجا هم بذارم؟'),
    ('خطا هنگام ثبت دیدگاه', 'وقتی دیدگاه طولانی می‌نویسم صفحه ریفرش می‌شه و متنم از بین می‌ره.'),
    ('پیشنهاد افزودن حالت تاریک', 'سایت در شب چشم رو اذیت می‌کنه، حالت تاریک اضافه کنید.'),
    ('مشکل ورود با موبایل', 'از گوشی نمی‌تونم وارد حسابم بشم، دکمه ورود کار نمی‌کنه.'),
    ('تشکر از تیم پشتیبانی', 'فقط خواستم بابت پاسخگویی سریعتون تشکر کنم. عالی هستید!'),
    ('گزارش لینک خراب در یک مقاله', 'در مقاله آموزش داکر، لینک دانلود فایل تمرین کار نمی‌کنه.'),
    ('سوال درباره کسب درآمد از نویسندگی', 'آیا برنامه‌ای برای پرداخت به نویسندگان فعال دارید؟'),
    ('مشکل نمایش فونت در فایرفاکس', 'فونت سایت در مرورگر فایرفاکس درست لود نمی‌شه.'),
]

REPLIES_STAFF = [
    'سلام، ممنون از گزارش شما. در حال بررسی موضوع هستیم و به زودی نتیجه را اطلاع می‌دهیم.',
    'درود بر شما، مشکل شناسایی و برطرف شد. لطفاً یک بار دیگر امتحان کنید.',
    'پیشنهاد خوبی است! به تیم فنی منتقل شد و در نسخه‌های بعدی اعمال خواهد شد.',
]
REPLIES_USER = [
    'ممنون از پیگیری، منتظر نتیجه هستم.',
    'بله تست کردم، حل شد. سپاس فراوان 🙏',
]

NOTIFICATIONS = [
    'پست شما تایید و منتشر شد. 🎉',
    'دیدگاه جدیدی روی پست شما ثبت شد.',
    'به تیکت شما پاسخ داده شد.',
    'به جمع نویسندگان وبلاگ خوش آمدید! ✨',
]


def unique_slug(model, base):
    slug = slugify(base) or 'item'
    candidate = slug
    i = 2
    while model.objects.filter(slug=candidate).exists():
        candidate = f'{slug}-{i}'
        i += 1
    return candidate


class Command(BaseCommand):
    help = 'پرکردن دیتابیس با داده‌های نمایشی فارسی برای تست'

    def add_arguments(self, parser):
        parser.add_argument('--posts', type=int, default=48, help='تعداد پست (پیش‌فرض: 48)')
        parser.add_argument('--users', type=int, default=10, help='تعداد کاربر (پیش‌فرض: 10)')
        parser.add_argument('--tickets', type=int, default=10, help='تعداد تیکت (پیش‌فرض: 10)')

    def handle(self, *args, **options):
        random.seed(42)
        now = timezone.now()

        # ---------- مدیر ----------
        admin, created = User.objects.get_or_create(
            username='admin',
            defaults={'email': 'admin@example.com', 'is_staff': True, 'is_superuser': True,
                      'first_name': 'مدیر', 'last_name': 'سیستم'},
        )
        if created:
            admin.set_password('admin1234')
            admin.save()
            self.stdout.write(self.style.SUCCESS('✓ مدیر ساخته شد  —  نام کاربری: admin  رمز: admin1234'))

        # ---------- کاربران ----------
        users = [admin]
        for i in range(options['users']):
            username = f'user{i + 1}'
            fn = FIRST_NAMES[i % len(FIRST_NAMES)]
            ln = LAST_NAMES[i % len(LAST_NAMES)]
            user, created = User.objects.get_or_create(
                username=username,
                defaults={'email': f'{username}@example.com', 'first_name': fn, 'last_name': ln},
            )
            if created:
                user.set_password('demo1234')
                user.save()
            profile = getattr(user, 'profile', None)
            if profile is not None:
                profile.bio = random.choice(BIOS)
                profile.location = random.choice(LOCATIONS)
                profile.save()
            users.append(user)
        self.stdout.write(self.style.SUCCESS(f'✓ {len(users)} کاربر آماده شد (رمز همه: demo1234)'))

        # ---------- دسته‌بندی‌ها ----------
        all_cats = []
        for order, (root_name, children) in enumerate(CATEGORIES.items()):
            root, created = Category.objects.get_or_create(
                name=root_name,
                parent=None,
                defaults={'slug': unique_slug(Category, CATEGORY_SLUGS.get(root_name, root_name)),
                          'description': f'مقالات و آموزش‌های حوزه {root_name}',
                          'is_active': True, 'order': order},
            )
            all_cats.append(root)
            for j, child_name in enumerate(children):
                child, created = Category.objects.get_or_create(
                    name=child_name,
                    parent=root,
                    defaults={'slug': unique_slug(Category, CATEGORY_SLUGS.get(child_name, child_name)),
                              'description': f'زیرمجموعه {root_name} — {child_name}',
                              'is_active': True, 'order': j},
                )
                all_cats.append(child)
        self.stdout.write(self.style.SUCCESS(f'✓ {len(all_cats)} دسته‌بندی آماده شد'))

        # ---------- برچسب‌ها ----------
        tags = []
        for name in TAGS:
            tag, created = Tag.objects.get_or_create(
                name=name,
                defaults={'slug': unique_slug(Tag, TAG_SLUGS.get(name, name)), 'is_active': True,
                          'color': random.choice(TAG_COLORS),
                          'description': f'مطالب مرتبط با {name}'},
            )
            tags.append(tag)
        self.stdout.write(self.style.SUCCESS(f'✓ {len(tags)} برچسب آماده شد'))

        # ---------- پست‌ها ----------
        statuses = ['published'] * 7 + ['pending'] * 1 + ['draft'] * 1 + ['rejected'] * 1
        created_posts = 0
        posts = list(Post.objects.all())
        for i in range(options['posts']):
            topic = TITLE_TOPICS[i % len(TITLE_TOPICS)]
            pattern_idx = (i // len(TITLE_TOPICS)) % len(TITLE_PATTERNS)
            pattern = TITLE_PATTERNS[pattern_idx]
            title = pattern.format(topic=topic)
            slug_base = PATTERN_SLUGS[pattern_idx] + '-' + TOPIC_SLUGS.get(topic, 'post')
            if Post.objects.filter(title=title).exists():
                continue
            body_parts = random.sample(PARAGRAPHS, k=random.randint(3, 5))
            content = ('\n\n').join(body_parts)
            status = random.choice(statuses)
            published_at = now - timedelta(days=random.randint(0, 180),
                                           hours=random.randint(0, 23),
                                           minutes=random.randint(0, 59))
            post = Post(
                title=title,
                slug=unique_slug(Post, slug_base),
                content=content,
                excerpt=body_parts[0][:180] + '…',
                author=random.choice(users),
                category=random.choice(all_cats),
                status=status,
                views_count=random.randint(15, 4800) if status == 'published' else random.randint(0, 40),
                likes=random.randint(0, 350),
                reading_time=random.randint(3, 14),
                published_at=published_at,
            )
            post.save()
            post.tags.set(random.sample(tags, k=random.randint(1, 4)))
            posts.append(post)
            created_posts += 1
        self.stdout.write(self.style.SUCCESS(f'✓ {created_posts} پست جدید ساخته شد'))

        # ---------- دیدگاه‌ها ----------
        created_comments = 0
        published = [p for p in posts if p.status == 'published']
        for post in published:
            if post.comments.exists():
                continue
            for _ in range(random.randint(1, 5)):
                commenter = random.choice(users)
                Comment.objects.create(
                    post=post,
                    author=commenter,
                    name=commenter.get_full_name() or commenter.username,
                    email=commenter.email,
                    body=random.choice(COMMENTS),
                    active=random.random() < 0.85,
                )
                created_comments += 1
        self.stdout.write(self.style.SUCCESS(f'✓ {created_comments} دیدگاه ساخته شد'))

        # ---------- تیکت‌ها ----------
        created_tickets = 0
        ticket_statuses = ['new', 'in_progress', 'answered', 'closed']
        for i in range(min(options['tickets'], len(TICKETS))):
            subject, message = TICKETS[i]
            if Ticket.objects.filter(subject=subject).exists():
                continue
            owner = random.choice(users[1:]) if len(users) > 1 else admin
            status = ticket_statuses[i % len(ticket_statuses)]
            ticket = Ticket.objects.create(
                subject=subject,
                message=message,
                name=owner.get_full_name() or owner.username,
                email=owner.email,
                mobile='0912' + str(random.randint(1000000, 9999999)),
                priority=random.choice(['low', 'medium', 'high']),
                status=status,
                user=owner,
            )
            if status in ('in_progress', 'answered', 'closed'):
                TicketReply.objects.create(ticket=ticket, user=admin, message=random.choice(REPLIES_STAFF))
            if status in ('answered', 'closed'):
                TicketReply.objects.create(ticket=ticket, user=owner, message=random.choice(REPLIES_USER))
            created_tickets += 1
        self.stdout.write(self.style.SUCCESS(f'✓ {created_tickets} تیکت ساخته شد'))

        # ---------- اعلان‌ها ----------
        created_notes = 0
        for user in users[1:]:
            if Notification.objects.filter(user=user).exists():
                continue
            for msg in random.sample(NOTIFICATIONS, k=random.randint(2, 4)):
                Notification.objects.create(user=user, message=msg, is_read=random.random() < 0.5)
                created_notes += 1
        self.stdout.write(self.style.SUCCESS(f'✓ {created_notes} اعلان ساخته شد'))

        # ---------- به‌روزرسانی آمار پروفایل‌ها ----------
        for user in users:
            profile = getattr(user, 'profile', None)
            if profile is not None and hasattr(profile, 'update_stats'):
                profile.update_stats()

        self.stdout.write(self.style.SUCCESS(''))
        self.stdout.write(self.style.SUCCESS('✔ داده‌های نمایشی با موفقیت ایجاد شد!'))
        self.stdout.write('  ورود مدیر:   admin / admin1234')
        self.stdout.write('  ورود کاربران: user1 تا userN / demo1234')
