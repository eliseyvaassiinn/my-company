from rest_framework.routers import DefaultRouter
from .views import (
    CategoryViewSet,
    ManufacturerViewSet,
    ProductViewSet,
    CustomerViewSet,
    OrderViewSet,
)

router = DefaultRouter()

router.register('categories', CategoryViewSet)
router.register('manufacturers', ManufacturerViewSet)
router.register('products', ProductViewSet)
router.register('customers', CustomerViewSet)
router.register('orders', OrderViewSet)

urlpatterns = router.urls