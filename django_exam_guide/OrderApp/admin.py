"""
OrderApp Admin - Register Order (the Client-Product association)

EXAM TIP: Simple admin - list_display shows the association clearly.
"""
from django.contrib import admin
from .models import Order


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'client', 'product', 'quantity', 'order_date')
    list_filter = ('order_date',)
    search_fields = ('client__username', 'product__name')  # __ for related fields
