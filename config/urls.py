from django.contrib import admin
from django.urls import path, include, re_path
from core.views import react_app

urlpatterns = [
    path('admin/', admin.site.urls),

    # API
    path('api/', include('store.api.urls')),
    path('api/contact/', include('contacts.api.urls')),

    # Панель модерации Django
    path('moderation/', include('moderation.urls')),

    # Все остальные страницы обслуживает React
    re_path(r'^.*$', react_app),
]