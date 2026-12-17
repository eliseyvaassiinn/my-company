from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator


class Category(models.Model):
    name = models.CharField(
        max_length=100,
        unique=True,
        verbose_name="Назва категорії"
    )
    slug = models.SlugField(
        max_length=120,
        unique=True,
        help_text="URL-friendly назва"
    )
    description = models.TextField(
        blank=True,
        verbose_name="Опис"
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Дата створення"
    )

    class Meta:
        verbose_name = "Категорія"
        verbose_name_plural = "Категорії"
        ordering = ['name']
        constraints = [
            models.CheckConstraint(
                condition=models.Q(name__gt=''),
                name='category_name_not_empty'
            ),
        ]

    def __str__(self):
        return self.name


class Manufacturer(models.Model):
    name = models.CharField(
        max_length=150,
        unique=True,
        verbose_name="Назва виробника"
    )
    country = models.CharField(
        max_length=100,
        verbose_name="Країна"
    )
    website = models.URLField(
        max_length=200,
        blank=True,
        null=True,
        verbose_name="Веб-сайт"
    )
    email = models.EmailField(
        blank=True,
        null=True,
        verbose_name="Email"
    )
    logo = models.ImageField(
        upload_to='manufacturers/logos/',
        blank=True,
        null=True,
        verbose_name="Логотип"
    )
    established_year = models.PositiveIntegerField(
        validators=[MinValueValidator(1800), MaxValueValidator(2026)],
        blank=True,
        null=True,
        verbose_name="Рік заснування"
    )

    class Meta:
        verbose_name = "Виробник"
        verbose_name_plural = "Виробники"
        ordering = ['name']
        constraints = [
            models.CheckConstraint(
                condition=models.Q(established_year__gte=1800) |
                          models.Q(established_year__isnull=True),
                name='manufacturer_year_min'
            ),
            models.CheckConstraint(
                condition=models.Q(established_year__lte=2026) |
                          models.Q(established_year__isnull=True),
                name='manufacturer_year_max'
            ),
        ]

    def __str__(self):
        return self.name


class Product(models.Model):
    STATUS_CHOICES = [
        ('draft', 'Чернетка'),
        ('published', 'Опубліковано'),
        ('archived', 'Архів'),
    ]

    name = models.CharField(
        max_length=200,
        verbose_name="Назва товару"
    )
    slug = models.SlugField(
        max_length=250,
        unique=True,
        verbose_name="Slug"
    )
    image = models.ImageField(
        upload_to='products/',
        blank=True,
        null=True,
        verbose_name="Зображення товару"
    )
    description = models.TextField(
        verbose_name="Опис"
    )
    short_description = models.CharField(
        max_length=300,
        blank=True,
        verbose_name="Короткий опис"
    )

    category = models.ForeignKey(
        Category,
        on_delete=models.PROTECT,
        related_name='products',
        verbose_name="Категорія"
    )

    manufacturer = models.ForeignKey(
        Manufacturer,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='products',
        verbose_name="Виробник"
    )

    price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(0)],
        verbose_name="Ціна"
    )
    discount_price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        blank=True,
        null=True,
        verbose_name="Ціна зі знижкою"
    )

    stock_quantity = models.PositiveIntegerField(
        default=0,
        verbose_name="Кількість на складі"
    )
    sku = models.CharField(
        max_length=50,
        unique=True,
        verbose_name="Артикул (SKU)"
    )
    weight = models.FloatField(
        null=True,
        blank=True,
        verbose_name="Вага (кг)"
    )
    is_available = models.BooleanField(
        default=True,
        verbose_name="Доступний для продажу"
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='draft',
        verbose_name="Статус"
    )

    tags = models.JSONField(
        default=list,
        blank=True,
        verbose_name="Теги"
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Дата створення"
    )
    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name="Дата оновлення"
    )
    published_at = models.DateField(
        null=True,
        blank=True,
        verbose_name="Дата публікації"
    )

    additional_categories = models.ManyToManyField(
        Category,
        related_name='additional_products',
        blank=True,
        verbose_name="Додаткові категорії"
    )

    class Meta:
        verbose_name = "Товар"
        verbose_name_plural = "Товари"
        ordering = ['-created_at']

        indexes = [
            models.Index(fields=['price'], name='product_price_idx'),
            models.Index(fields=['status'], name='product_status_idx'),
        ]

        constraints = [
            models.CheckConstraint(
                condition=models.Q(price__gte=0),
                name='product_price_positive'
            ),
            models.CheckConstraint(
                condition=models.Q(discount_price__isnull=True) |
                          models.Q(discount_price__gte=0),
                name='product_discount_positive'
            ),
            models.CheckConstraint(
                condition=models.Q(discount_price__isnull=True) |
                          models.Q(discount_price__lte=models.F('price')),
                name='product_discount_lte_price'
            ),
            models.CheckConstraint(
                condition=models.Q(stock_quantity__gte=0),
                name='product_stock_nonnegative'
            ),
            models.CheckConstraint(
                condition=models.Q(weight__isnull=True) |
                          models.Q(weight__gte=0),
                name='product_weight_nonnegative'
            ),
            models.CheckConstraint(
                condition=models.Q(status__in=['draft', 'published', 'archived']),
                name='product_valid_status'
            ),
        ]

    def __str__(self):
        return self.name

    def get_final_price(self):
        return self.discount_price if self.discount_price else self.price


class Customer(models.Model):
    first_name = models.CharField(
        max_length=100,
        verbose_name="Ім'я"
    )
    last_name = models.CharField(
        max_length=100,
        verbose_name="Прізвище"
    )
    email = models.EmailField(
        unique=True,
        verbose_name="Email"
    )
    phone = models.CharField(
        max_length=20,
        verbose_name="Телефон"
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Дата реєстрації"
    )
    is_active = models.BooleanField(
        default=True,
        verbose_name="Активний"
    )

    class Meta:
        verbose_name = "Клієнт"
        verbose_name_plural = "Клієнти"

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


class Order(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Очікує обробки'),
        ('processing', 'Обробляється'),
        ('completed', 'Завершено'),
        ('cancelled', 'Скасовано'),
    ]

    customer = models.ForeignKey(
        Customer,
        on_delete=models.PROTECT,
        related_name='orders',
        verbose_name="Клієнт"
    )
    order_number = models.CharField(
        max_length=30,
        unique=True,
        verbose_name="Номер замовлення"
    )
    total_amount = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(0)],
        verbose_name="Загальна сума"
    )
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='pending',
        verbose_name="Статус"
    )
    delivery_address = models.CharField(
        max_length=255,
        verbose_name="Адреса доставки"
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Дата замовлення"
    )

    class Meta:
        verbose_name = "Замовлення"
        verbose_name_plural = "Замовлення"
        ordering = ['-created_at']

    def __str__(self):
        return self.order_number