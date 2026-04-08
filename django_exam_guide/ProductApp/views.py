"""
ProductApp Views - List and detail views

EXAM TIP: Simple function-based views. get_object_or_404 for detail.
"""
from django.shortcuts import render, get_object_or_404
from .models import Product


def product_list(request):
    """List all products, ordered by name"""
    products = Product.objects.all().order_by('name')
    return render(request, 'products/product_list.html', {'products': products})


def product_detail(request, pk):
    """Show one product and its orders (via related_name)"""
    product = get_object_or_404(Product, pk=pk)
    return render(request, 'products/product_detail.html', {'product': product})
