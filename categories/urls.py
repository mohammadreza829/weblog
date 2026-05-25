from django.urls import path
from . import views

app_name = "categories"

urlpatterns = [
    path("", views.category_list, name="category_list"),
    path("<slug:slug>/", views.category_detail, name="category-detail"),
    path("roots/", views.root_category, name="root-category")
]
