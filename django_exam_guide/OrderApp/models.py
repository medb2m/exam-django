"""
OrderApp - Order model (ASSOCIATION between Client and Product)

EXAM TIP: This is the "association" or "operation" that links the logged-in
user (Client) to another entity (Product). Created via request.user in views.
"""
from django.db import models
from django.core.exceptions import ValidationError
from datetime import date

# Import settings to get the custom user model (works with AUTH_USER_MODEL)
from django.conf import settings
from ProductApp.models import Product


class Order(models.Model):
    """
    Order = Association: Client (user) + Product
    When a logged-in client orders a product, we create Order(client=request.user, product=...)
    """
    # ForeignKey to our custom User (Client)
    client = models.ForeignKey(
        settings.AUTH_USER_MODEL,  # Use this, not 'UserApp.Client' directly
        on_delete=models.CASCADE,
        related_name='orders'
    )
    
    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name='orders'
    )
    
    quantity = models.PositiveIntegerField(default=1)
    order_date = models.DateTimeField(auto_now_add=True)
    
    # clean() for cross-field validation (exam favorite!)
    def clean(self):
        super().clean()
        # Example: could add date validation here if we had date fields
        if self.quantity and self.quantity < 1:
            raise ValidationError({'quantity': "Quantity must be at least 1"})

    def __str__(self):
        return f"Order {self.id}: {self.client} - {self.product}"
