from django.contrib import admin
from django.urls import path, include, re_path
from django.conf import settings
from django.conf.urls.static import static
from core.views import react_app

urlpatterns = [
    path('admin/', admin.site.urls),

    # API
    path('api/', include('store.api.urls')),
    path('api/contact/', include('contacts.api.urls')),

    # Панель модерации Django
    path('moderation/', include('moderation.urls')),

    # React frontend
    re_path(r'^.*$', react_app),
]

if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT
    )