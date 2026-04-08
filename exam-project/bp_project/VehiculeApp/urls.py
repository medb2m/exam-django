from django.urls import path
from . import views

urlpatterns = [
    path('', views.vehicule_list, name='vehicule_list'),
    path('vehicule/<int:pk>/', views.vehicule_detail, name='vehicule_detail'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
]