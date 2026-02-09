"""
Admin configuration for products app.
"""

from django.contrib import admin
from .models import Product


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    """Admin interface for Product model."""

    list_display = ("name", "sku", "price", "stock", "is_available", "is_delete")
    list_filter = ("is_available", "is_delete", "category", "created_at")
    search_fields = ("name", "sku", "shop")
    readonly_fields = ("id", "created_at", "updated_at")
    fieldsets = (
        ("Basic Info", {"fields": ("id", "name", "sku", "description", "picture")}),
        (
            "Sales Info",
            {"fields": ("shop", "location", "category", "price", "discount")},
        ),
        ("Inventory", {"fields": ("stock", "is_available")}),
        ("Status", {"fields": ("is_delete", "created_at", "updated_at")}),
    )
