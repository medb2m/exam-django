"""
OrderApp URL configuration

EXAM TIP: create_order and my_orders need login (see @login_required in views).
"""
from django.urls import path
from . import views

urlpatterns = [
    path('', views.my_orders, name='my_orders'),
    path('create/<int:pk>/', views.create_order, name='create_order'),
]
