from django.contrib import admin
from .models import Client

# Register your models here.
@admin.register(Client)
class ClientAdmin(admin.ModelAdmin):
    list_display = ('client_id', 'first_name', 'last_name')
    # Recherche par identifiant 
    search_fields = ('client_id',) 
    # Important : pour l'autocomplete dans RoomAdmin
    search_fields = ('username', 'client_id')