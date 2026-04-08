"""
ProductApp - Category and Product models

EXAM TIP: Covers ForeignKey, validators, choices, and common field types.
"""
from django.db import models
from django.core.validators import MinLengthValidator, MinValueValidator, RegexValidator


class Category(models.Model):
    """
    Simple entity - no relations to other custom models.
    """
    # CharField: max_length is REQUIRED
    # MinLengthValidator: custom error message
    name = models.CharField(
        max_length=100,
        validators=[MinLengthValidator(3, "Name must be at least 3 characters")]
    )
    
    # TextField: for long text, no max_length required
    description = models.TextField(blank=True)
    
    # Timestamps - common pattern
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name


class Product(models.Model):
    """
    Product has ForeignKey to Category (Many products per Category).
    """
    # Choices: dropdown of fixed values
    TYPE_CHOICES = [
        ('simple', 'Simple'),
        ('premium', 'Premium'),
    ]
    
    name = models.CharField(max_length=200)
    
    # ForeignKey: Many-to-One (many Products per Category)
    # on_delete=CASCADE: if Category deleted, delete its Products
    # related_name: category.products.all() to get all products
    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name='products'
    )
    
    product_type = models.CharField(max_length=10, choices=TYPE_CHOICES)
    
    # DecimalField: for money (more precise than FloatField)
    # MinValueValidator: price cannot be negative
    price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(0)]
    )
    
    is_available = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
