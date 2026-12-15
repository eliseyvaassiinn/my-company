from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('core.urls')),
    path('contacts/', include('contacts.urls')),
    path('moderation/', include('moderation.urls')),
    
]

handler404 = 'core.views.custom_404'