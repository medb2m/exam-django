from django.db import models
from django.core.validators import MinLengthValidator

# Create your models here.

class Category(models.Model):
    category_name = models.CharField(
        max_length=100,
        validators=[MinLengthValidator(10, "Le nom de la catégorie doit contenir entre 10 et 100 caractères.")]
    )
    description = models.TextField()

    search_fields = ['category_name']

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.category_name