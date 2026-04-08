"""
OrderApp Views - User associations (MOST IMPORTANT FOR EXAM!)

EXAM TIP: request.user = current logged-in Client.
          Use it to create associations: Order(client=request.user, product=...)
"""
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from ProductApp.models import Product
from .models import Order


@login_required  # Redirects to login if not authenticated
def create_order(request, pk):
    """
    Create Order = Association between current user (Client) and Product.
    THE KEY: client=request.user
    """
    product = get_object_or_404(Product, pk=pk)
    
    # Create the association: current user + product
    Order.objects.create(
        client=request.user,  # <-- Current logged-in user!
        product=product,
        quantity=1
    )
    
    messages.success(request, f"Order placed for {product.name}")
    return redirect('my_orders')


@login_required
def my_orders(request):
    """
    List only the current user's orders.
    Filter by: client=request.user
    """
    orders = Order.objects.filter(client=request.user).order_by('-order_date')
    return render(request, 'orders/my_orders.html', {'orders': orders})
