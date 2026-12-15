
from django.urls import path
from . import views

app_name = 'moderation'

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('<str:model_name>/', views.entity_list, name='entity_list'),
    path('<str:model_name>/add/', views.entity_create, name='entity_create'),
    path('<str:model_name>/<int:pk>/edit/', views.entity_update, name='entity_update'),
    path('<str:model_name>/<int:pk>/delete/', views.entity_delete, name='entity_delete'),
]
