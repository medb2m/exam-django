"""
Project URL configuration

EXAM TIP: include() forwards URLs to app-specific url.py files.
"""
from django.contrib import admin
from django.urls import path, include
from django.views.generic import RedirectView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', RedirectView.as_view(url='/products/', permanent=False)),
    path('products/', include('ProductApp.urls')),
    path('orders/', include('OrderApp.urls')),
    path('auth/', include('django.contrib.auth.urls')),  # Login/logout
]
