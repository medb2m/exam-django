from django.db import models

# Create your models here.
from django.contrib.auth.models import AbstractUser
from django.core.exceptions import ValidationError

def validate_gmail(value):
    if not value.endswith('@gmail.com'):
        raise ValidationError(
            "Veuillez entrer une adresse email valide appartenant au domaine gmail.com (ex : example@gmail.com)."
        )

class Client(AbstractUser):
    client_id = models.CharField(max_length=100, primary_key=True)
    email = models.EmailField(unique=True, validators=[validate_gmail])
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"