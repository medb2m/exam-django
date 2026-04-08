"""
ProductApp Admin - Register Category and Product

EXAM TIP: 
- list_display: columns shown in list
- search_fields: required for autocomplete_fields on related models
- list_filter: sidebar filters
- autocomplete_fields: dropdown with search (Category must have search_fields!)
- list_per_page: pagination
"""
from django.contrib import admin
from .models import Category, Product


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    # Columns in the list view
    list_display = ('id', 'name', 'description')
    
    # Enables search - REQUIRED for autocomplete in ProductAdmin
    search_fields = ('name',)


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    # All fields except timestamps (dynamic approach from exam-project)
    list_display = [f.name for f in Product._meta.fields if f.name != 'created_at']
    
    # Sidebar filters
    list_filter = ('category', 'product_type', 'is_available')
    
    # Search by name
    search_fields = ('name',)
    
    # Pagination - small number to see it in action
    list_per_page = 5
    
    # Dropdown with search instead of full list (needs search_fields in Category)
    autocomplete_fields = ['category']
