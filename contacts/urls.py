from django.urls import path
from . import views

urlpatterns = [
    path('', views.contacts_home, name='contacts'),
    path('france/', views.france, name='france'),
    path('ukraine/', views.ukraine, name='ukraine'),
    path('austria/', views.austria, name='austria'),
]