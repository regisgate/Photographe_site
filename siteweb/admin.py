from django.contrib import admin
from .models import Category, ContactMessage, Photo


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "slug", "order")
    prepopulated_fields = {"slug": ("name",)}
    ordering = ("order", "name")


@admin.register(Photo)
class PhotoAdmin(admin.ModelAdmin):
    list_display = ("__str__", "category", "order", "is_featured", "created_at")
    list_filter = ("category", "is_featured")
    search_fields = ("title", "alt_text")
    ordering = ("category", "order", "-created_at")


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "subject", "created_at")
    search_fields = ("name", "email", "subject")
    ordering = ("-created_at",)