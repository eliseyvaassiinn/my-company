from django.conf import settings
from django.http import FileResponse, Http404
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


def catalog(request):
    products = [
        Product(
            'Ноутбук Lenovo', 'Електроніка', 899, 10,
            'https://th.bing.com/th/id/OIP.Nwlhf9Cs5012CnUqmX0z7QHaGc?w=221&h=193&c=7&r=0&o=7&dpr=1.1&pid=1.7&rm=3'
        ),
        Product(
            'Смартфон Samsung', 'Електроніка', 650, 15,
            'https://th.bing.com/th/id/OIP.-SBZ99Zus-OXPeutOkIMagHaHa?w=179&h=180&c=7&r=0&o=7&dpr=1.1&pid=1.7&rm=3'
        ),
        Product(
            'Навушники Sony', 'Аксесуари', 120, 5,
            'https://th.bing.com/th/id/OIP.GYoiQh-HGwz2_-PBlfr_9gHaG_?w=199&h=187&c=7&r=0&o=7&dpr=1.1&pid=1.7&rm=3'
        ),
        Product('Рюкзак Nike', 'Аксесуари', 75, 0),
        Product('Смарт-годинник Apple', 'Гаджети', 399, 12),
        Product('Компьютер ASUS', 'Електроніка', 5500, 8),
    ]

    current_hour = datetime.now().hour

    if current_hour < 12:
        greeting = 'Доброго ранку!'
    elif current_hour < 18:
        greeting = 'Добрий день!'
    else:
        greeting = 'Добрий вечір!'

    return render(request, 'home.html', {
        'title': 'Каталог товарів',
        'products': products,
        'greeting': greeting,
        'products_count': len(products),
    })


def home(request):
    return catalog(request)


def news(request):
    return render(request, 'news.html', {'title': 'Новини'})


def management(request):
    return render(request, 'management.html', {'title': 'Керівництво'})


def about(request):
    return render(request, 'about.html', {'title': 'Про компанію'})


def contacts(request):
    return render(request, 'contacts.html', {'title': 'Контакти'})


def custom_404(request, exception):
    return render(request, '404.html', status=404)

def react_app(request):
    index_file = settings.BASE_DIR / 'static' / 'react' / 'index.html'

    if not index_file.exists():
        raise Http404('React build not found. Run npm run build.')

    return FileResponse(index_file.open('rb'), content_type='text/html')