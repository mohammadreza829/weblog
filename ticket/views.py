# 🔹 باگ‌فیکسهای این فایل:
# 1. هر کسی با داشتن pk می‌توانست تیکت دیگران را ببیند و پاسخ بدهد (کنترل دسترسی اضافه شد)
# 2. لیست تیکت‌های کاربر وجود نداشت (اضافه شد)
# 3. وضعیت تیکت بعد از پاسخ به‌روز نمی‌شد (پاسخ کارمند = answered، پاسخ کاربر = in_progress)
# 4. امکان بستن تیکت اضافه شد

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from django.shortcuts import get_object_or_404, redirect, render

from .forms import TicketForm, TicketReplyForm
from .models import Ticket, TicketReply


def _can_access(request, ticket):
    """فقط صاحب تیکت، ادمین یا مسئول رسیدگی اجازه دسترسی دارند"""
    if request.user.is_authenticated:
        if request.user.is_staff or ticket.user == request.user or ticket.assigned_to == request.user:
            return True
    # تیکت‌های مهمان (بدون کاربر) فقط برای کاربر مهمان همان نشست قابل مشاهده است
    if ticket.user is None:
        return ticket.pk in request.session.get('guest_tickets', [])
    return False


@login_required
def ticket_list(request):
    """لیست تیکت‌های کاربر (یا همه تیکت‌ها برای ادمین)"""
    if request.user.is_staff:
        tickets = Ticket.objects.all()
    else:
        tickets = Ticket.objects.filter(user=request.user)
    return render(request, 'ticket/ticket_list.html', {'tickets': tickets})


def ticket_create(request):
    """ثبت تیکت جدید"""
    if request.method == 'POST':
        form = TicketForm(request.POST)
        if form.is_valid():
            ticket = form.save(commit=False)
            if request.user.is_authenticated:
                ticket.user = request.user
            ticket.save()
            if not request.user.is_authenticated:
                guest = request.session.get('guest_tickets', [])
                guest.append(ticket.pk)
                request.session['guest_tickets'] = guest
            messages.success(request, 'تیکت شما با موفقیت ثبت شد. کارشناسان ما به زودی پاسخ می‌دهند.')
            return redirect('ticket:ticket_detail', pk=ticket.pk)
    else:
        initial = {}
        if request.user.is_authenticated:
            initial = {
                'name': request.user.get_full_name() or request.user.username,
                'email': request.user.email,
            }
        form = TicketForm(initial=initial)
    return render(request, 'ticket/ticket_form.html', {'form': form})


def ticket_detail(request, pk):
    """نمایش جزئیات تیکت و پاسخ‌ها"""
    ticket = get_object_or_404(Ticket, pk=pk)
    if not _can_access(request, ticket):
        return HttpResponseForbidden('شما اجازه مشاهده این تیکت را ندارید.')

    replies = ticket.replies.select_related('user').order_by('created_at')
    reply_form = TicketReplyForm()
    context = {
        'ticket': ticket,
        'replies': replies,
        'reply_form': reply_form,
    }
    return render(request, 'ticket/ticket_detail.html', context)


def ticket_reply(request, pk):
    """ثبت پاسخ جدید برای یک تیکت"""
    ticket = get_object_or_404(Ticket, pk=pk)
    if not _can_access(request, ticket):
        return HttpResponseForbidden('شما اجازه پاسخ به این تیکت را ندارید.')

    if ticket.status == 'closed':
        messages.error(request, 'این تیکت بسته شده و امکان پاسخ وجود ندارد.')
        return redirect('ticket:ticket_detail', pk=ticket.pk)

    if request.method == 'POST':
        form = TicketReplyForm(request.POST)
        if form.is_valid():
            reply = form.save(commit=False)
            reply.ticket = ticket
            if request.user.is_authenticated:
                reply.user = request.user
            reply.save()
            # 🔹 به‌روزرسانی وضعیت تیکت
            if request.user.is_authenticated and request.user.is_staff:
                ticket.status = 'answered'
            else:
                ticket.status = 'in_progress'
            ticket.save(update_fields=['status', 'updated_at'])
            messages.success(request, 'پاسخ شما ثبت شد.')
    return redirect('ticket:ticket_detail', pk=ticket.pk)


def ticket_close(request, pk):
    """بستن تیکت توسط صاحب تیکت یا ادمین"""
    ticket = get_object_or_404(Ticket, pk=pk)
    if not _can_access(request, ticket):
        return HttpResponseForbidden('شما اجازه بستن این تیکت را ندارید.')
    ticket.status = 'closed'
    ticket.save(update_fields=['status', 'updated_at'])
    messages.success(request, 'تیکت بسته شد.')
    return redirect('ticket:ticket_detail', pk=ticket.pk)
