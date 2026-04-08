"""
UserApp - Custom User Model (Client)

EXAM TIP: When exam asks for "Client" or custom user, extend AbstractUser.
Don't forget: AUTH_USER_MODEL = 'UserApp.Client' in settings.py
"""
from django.contrib.auth.models import AbstractUser, UserManager
from django.db import models
from django.core.exceptions import ValidationError


class ClientManager(UserManager):
    """Custom manager so createsuperuser works with client_id as pk."""
    def create_user(self, username, email=None, password=None, **extra_fields):
        extra_fields.setdefault('client_id', username)
        return super().create_user(username, email, password, **extra_fields)

    def create_superuser(self, username, email=None, password=None, **extra_fields):
        extra_fields.setdefault('client_id', username)
        return super().create_superuser(username, email, password, **extra_fields)


# Custom validator example - validators go in models.py or validators.py
def validate_gmail(value):
    """Example: Only allow @gmail.com emails"""
    if not value.endswith('@gmail.com'):
        raise ValidationError("Email must be @gmail.com")


class Client(AbstractUser):
    """
    Custom User model. AbstractUser gives us: username, password, first_name,
    last_name, email, is_staff, is_active, date_joined, etc.
    
    We add our custom fields.
    """
    # primary_key=True: use this instead of default 'id'
    client_id = models.CharField(max_length=100, primary_key=True)
    
    # unique=True: no duplicate emails in database
    # validators: custom validation (validate_gmail)
    email = models.EmailField(unique=True, validators=[validate_gmail])
    
    # auto_now_add: set once when created
    created_at = models.DateTimeField(auto_now_add=True)
    
    # auto_now: updated every time we save
    updated_at = models.DateTimeField(auto_now=True)

    objects = ClientManager()

    def __str__(self):
        return f"{self.first_name} {self.last_name}"
