"""
UserApp Admin - Register Client in admin dashboard

EXAM TIP: list_display = columns in list view
          search_fields = enables search bar
"""
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import Client


@admin.register(Client)
class ClientAdmin(BaseUserAdmin):
    """
    Use BaseUserAdmin to get standard user admin (password change, etc.)
    We customize list_display and search_fields.
    """
    list_display = ('client_id', 'username', 'first_name', 'last_name', 'email')
    search_fields = ('client_id', 'username', 'email')
    ordering = ('client_id',)
    list_filter = ('is_staff', 'is_active')
    
    # Add client_id to the "Add user" form (required when using custom pk)
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('client_id', 'username', 'email', 'first_name', 'last_name', 'password1', 'password2'),
        }),
    )
