from rest_framework import viewsets
from store.models import Category, Manufacturer, Product, Customer, Order

from .serializers import (
    CategorySerializer,
    ManufacturerSerializer,
    ProductSerializer,
    CustomerSerializer,
    OrderSerializer,
)

from .pagination import ProductPagination


class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer

    search_fields = ['name', 'slug', 'description']
    ordering_fields = ['name', 'created_at']
    filterset_fields = ['name']


class ManufacturerViewSet(viewsets.ModelViewSet):
    queryset = Manufacturer.objects.all()
    serializer_class = ManufacturerSerializer

    search_fields = ['name', 'country', 'email', 'website']
    ordering_fields = ['name', 'country', 'established_year']
    filterset_fields = ['country', 'established_year']


class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    pagination_class = ProductPagination

    search_fields = [
        'name',
        'slug',
        'description',
        'short_description',
        'sku',
        'category__name',
        'manufacturer__name',
    ]

    ordering_fields = [
        'name',
        'price',
        'created_at',
        'stock_quantity',
    ]

    filterset_fields = [
        'category',
        'manufacturer',
        'status',
        'is_available',
    ]


class CustomerViewSet(viewsets.ModelViewSet):
    queryset = Customer.objects.all()
    serializer_class = CustomerSerializer

    search_fields = ['first_name', 'last_name', 'email', 'phone']
    ordering_fields = ['first_name', 'last_name', 'created_at']
    filterset_fields = ['is_active']


class OrderViewSet(viewsets.ModelViewSet):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer

    search_fields = [
        'order_number',
        'customer__first_name',
        'customer__last_name',
        'customer__email',
        'delivery_address',
    ]

    ordering_fields = ['created_at', 'total_amount']
    filterset_fields = ['status', 'customer']