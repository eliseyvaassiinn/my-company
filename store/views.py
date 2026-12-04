
from datetime import datetime

from django.shortcuts import render


class Product:
    def __init__(self, name, category, price, discount, image_url=None):
        self.name = name
        self.category = category
        self.price = price
        self.discount = discount
        self.image_url = image_url
        self.final_price = price * (1 - discount / 100)


class CompanyInfo:
    def __init__(self, name, city, employees):
        self.name = name
        self.city = city
        self.employees = employees


def catalog(request):
    products = [
        Product(
            'Кросівки', 'Взуття', 120, 5,
            'https://th.bing.com/th/id/OIP.GYoiQh-HGwz2_-PBlfr_9gHaG_?w=199&h=187&c=7&r=0&o=7&dpr=1.1&pid=1.7&rm=3'
        ),
        Product('Рюкзак Nike', 'Аксесуари', 75, 0),
        Product('Смарт-годинник Apple', 'Гаджети', 399, 12),
        Product('Комп’ютер ASUS', 'Електроніка', 5500, 8),
    ]

    current_hour = datetime.now().hour

    if current_hour < 12:
        greeting = 'Доброго ранку!'
    elif current_hour < 18:
        greeting = 'Добрий день!'
    else:
        greeting = 'Добрий вечір!'

    company = CompanyInfo(
        name='MyCompany',
        city='Kyiv',
        employees=25
    )

    company_data = {
        'year': 2026,
        'specialization': 'Продаж електроніки та аксесуарів',
        'advantages': [
            'Висока якість',
            'Швидка доставка',
            'Гарантія на товари',
        ],
    }

    context = {
        'title': 'Каталог товарів',
        'products': products,
        'greeting': greeting,
        'products_count': len(products),
        'company': company,
        'company_data': company_data,
    }

    return render(request, 'home.html', context)


def home(request):
    return catalog(request)


def news(request):
    return render(request, 'news.html', {'title': 'Новини'})
