from django.contrib import admin
from .models import Category, Manufacturer, Product


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'slug', 'created_at')
    search_fields = ('name', 'slug')
    ordering = ('name',)


@admin.register(Manufacturer)
class ManufacturerAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'country', 'established_year')
    search_fields = ('name', 'country')
    ordering = ('name',)


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'name',
        'category',
        'manufacturer',
        'price',
        'discount_price',
        'stock_quantity',
        'status',
    )

    list_filter = (
        'category',
        'manufacturer',
        'status',
        'is_available',
    )

    search_fields = (
        'name',
        'sku',
        'description',
    )

    ordering = ('-created_at',)

    filter_horizontal = ('additional_categories',)