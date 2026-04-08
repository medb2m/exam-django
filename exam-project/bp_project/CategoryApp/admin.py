from django.contrib import admin
from .models import Category
# Register your models here.
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    # Logique "SAUF" : on prend tous les champs du modèle sauf les deux spécifiés
    list_display = [field.name for field in Category._meta.fields 
                    if field.name not in ['created_at', 'updated_at']]
    # Recherche par nom de catégorie
    search_fields = ('category_name',)