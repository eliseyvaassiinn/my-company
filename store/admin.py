from django.contrib import admin
from django.utils.html import format_html
from .models import Category, Manufacturer, Product


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'slug', 'created_at')
    search_fields = ('name', 'slug')
    ordering = ('name',)
    readonly_fields = ('created_at',)
    prepopulated_fields = {'slug': ('name',)}
    list_per_page = 20


@admin.register(Manufacturer)
class ManufacturerAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'country', 'logo_preview', 'established_year')
    search_fields = ('name', 'country', 'email')
    ordering = ('name',)
    list_filter = ('country', 'established_year')
    readonly_fields = ('logo_preview',)
    list_per_page = 20

    fields = (
        'name',
        'country',
        'website',
        'email',
        'logo',
        'logo_preview',
        'established_year',
    )

    @admin.display(description='Логотип')
    def logo_preview(self, obj):
        if obj and obj.logo:
            return format_html(
                '<img src="{}" width="70" height="70" '
                'style="object-fit:contain;" />',
                obj.logo.url
            )
        return 'Немає логотипу'


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'image_preview',
        'name',
        'category',
        'manufacturer',
        'price',
        'discount_price',
        'stock_quantity',
        'status',
        'is_available',
    )

    list_filter = (
        'category',
        'manufacturer',
        'status',
        'is_available',
    )

    search_fields = (
        'name',
        'slug',
        'sku',
        'description',
    )

    ordering = ('-created_at',)
    readonly_fields = ('image_preview', 'created_at', 'updated_at')
    prepopulated_fields = {'slug': ('name',)}
    filter_horizontal = ('additional_categories',)
    list_per_page = 20
    list_editable = ('status', 'is_available')

    fieldsets = (
        ('Основна інформація', {
            'fields': (
                'name',
                'slug',
                'image',
                'image_preview',
                'description',
                'short_description',
            )
        }),
        ('Категоризація', {
            'fields': (
                'category',
                'additional_categories',
                'manufacturer',
            )
        }),
        ('Ціна та склад', {
            'fields': (
                'price',
                'discount_price',
                'stock_quantity',
                'sku',
                'weight',
            )
        }),
        ('Публікація', {
            'fields': (
                'status',
                'is_available',
                'tags',
                'published_at',
            )
        }),
        ('Дати', {
            'fields': (
                'created_at',
                'updated_at',
            )
        }),
    )

    @admin.display(description='Зображення')
    def image_preview(self, obj):
        if obj and obj.image:
            return format_html(
                '<img src="{}" width="70" height="70" '
                'style="object-fit:cover; border-radius:8px;" />',
                obj.image.url
            )
        return 'Немає зображення'