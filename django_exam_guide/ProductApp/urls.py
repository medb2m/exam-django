"""
ProductApp URL configuration

EXAM TIP: name='...' lets us use {% url 'product_list' %} in templates.
"""
from django.urls import path
from . import views

urlpatterns = [
    path('', views.product_list, name='product_list'),
    path('<int:pk>/', views.product_detail, name='product_detail'),
]
