
from decimal import Decimal

from django.core.management.base import BaseCommand
from store.models import Category, Manufacturer, Product, Customer, Order


class Command(BaseCommand):
    help = "Заповнює базу MyCompany тестовими даними"

    def handle(self, *args, **options):
        categories = []
        manufacturers = []
        customers = []

        # 1. Категорії
        category_names = [
            "Ноутбуки", "Смартфони", "Планшети", "Навушники", "Монітори",
            "Клавіатури", "Миші", "Принтери", "Камери", "Телевізори",
            "Аксесуари", "Колонки", "Мікрофони", "Годинники", "Планшети для малювання",
            "Ігрові консолі", "Мережеве обладнання", "Накопичувачі", "Процесори",
            "Відеокарти", "Оперативна пам'ять", "Материнські плати",
            "Блоки живлення", "Корпуси", "Охолодження"
        ]

        for i, name in enumerate(category_names, start=1):
            category, _ = Category.objects.get_or_create(
                slug=f"category-{i}",
                defaults={
                    "name": name,
                    "description": f"Категорія товарів: {name}"
                }
            )
            categories.append(category)

        # 2. Виробники
        manufacturer_names = [
            "Apple", "Samsung", "Lenovo", "ASUS", "Acer",
            "HP", "Dell", "Microsoft", "Sony", "LG",
            "Xiaomi", "Huawei", "Canon", "Epson", "Philips",
            "Logitech", "Razer", "MSI", "Gigabyte", "Intel",
            "AMD", "Kingston", "Corsair", "JBL", "Bose"
        ]

        for i, name in enumerate(manufacturer_names, start=1):
            manufacturer, _ = Manufacturer.objects.get_or_create(
                name=name,
                defaults={
                    "country": "USA" if i % 2 else "China",
                    "website": f"https://www.example{i}.com",
                    "email": f"contact{i}@example.com",
                    "established_year": 1980 + i
                }
            )
            manufacturers.append(manufacturer)

        # 3. Клієнти
        for i in range(1, 26):
            customer, _ = Customer.objects.get_or_create(
                email=f"customer{i}@example.com",
                defaults={
                    "first_name": f"Ім'я{i}",
                    "last_name": f"Прізвище{i}",
                    "phone": f"+38050100{i:04d}",
                    "is_active": True
                }
            )
            customers.append(customer)

        # 4. Товари
        for i in range(1, 26):
            price = Decimal(100 + i * 50)

            Product.objects.get_or_create(
                sku=f"MC-{i:04d}",
                defaults={
                    "name": f"Товар MyCompany {i}",
                    "slug": f"mycompany-product-{i}",
                    "description": f"Опис товару номер {i}",
                    "short_description": f"Якісний товар номер {i}",
                    "category": categories[(i - 1) % len(categories)],
                    "manufacturer": manufacturers[(i - 1) % len(manufacturers)],
                    "price": price,
                    "discount_price": price * Decimal("0.90"),
                    "stock_quantity": 10 + i,
                    "weight": 0.5 + i * 0.1,
                    "is_available": True,
                    "status": "published",
                    "tags": ["electronics", "mycompany"]
                }
            )

        # 5. Замовлення
        for i in range(1, 26):
            Order.objects.get_or_create(
                order_number=f"MC-ORDER-{i:04d}",
                defaults={
                    "customer": customers[(i - 1) % len(customers)],
                    "total_amount": Decimal(500 + i * 100),
                    "status": ["pending", "processing", "completed"][i % 3],
                    "delivery_address": f"м. Київ, вул. Прикладна, будинок {i}"
                }
            )

        self.stdout.write(
            self.style.SUCCESS(
                "Базу MyCompany успішно заповнено!"
            )
        )
