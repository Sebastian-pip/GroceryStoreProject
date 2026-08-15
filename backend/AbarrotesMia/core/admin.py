from django.contrib import admin

from .models import (
    Category,
    PriceHistory,
    Product,
    StockMovement
)

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name']
    search_fields = ['name']

@admin.register(PriceHistory)
class PriceHistoryAdmin(admin.ModelAdmin):
    list_display = ['product', 'old_price', 'new_price']
    search_fields = ['product__name']

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'sale_price', 'purchase_price', 'current_stock', 'min_stock', 'unit', 'status']
    list_filter = ['status', 'category']
    search_fields = ['name', 'category']

@admin.register(StockMovement)
class StockMovementAdmin(admin.ModelAdmin):
    list_display = ['product', 'movement_type', 'quantity', 'reason']
    list_filter = ['movement_type']
    search_fields = ['product__name']