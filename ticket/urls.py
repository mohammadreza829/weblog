from django.urls import path
from . import views

app_name = "ticket"

urlpatterns = [
    # لیست تیکت‌های کاربر
    path("", views.ticket_list, name="ticket_list"),

    # ثبت تیکت جدید
    path("create/", views.ticket_create, name="ticket_create"),

    # جزئیات تیکت
    path("<int:pk>/", views.ticket_detail, name="ticket_detail"),

    # پاسخ و بستن تیکت
    path("<int:pk>/reply/", views.ticket_reply, name="ticket_reply"),
    path("<int:pk>/close/", views.ticket_close, name="ticket_close"),
]
