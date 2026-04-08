from django.db import models
from django.core.validators import RegexValidator, MinLengthValidator, MinValueValidator
from django.core.exceptions import ValidationError
from datetime import date

from ClientApp.models import Client
from CategoryApp.models import Category


# Create your models here.
# 1. Validateur personnalisé pour l'Email
def validate_gmail(value):
    if not value.endswith('@gmail.com'):
        raise ValidationError("Veuillez entrer une adresse email gmail.com")

class Room(models.Model):
    # Contrainte Regex + Choices
    room_number = models.CharField(
        max_length=50,
        validators=[RegexValidator(regex=r'^Room[A-Za-z]\d+$', message="Le numéro de la chambre n'est pas valide.")]
    )
    room_type = models.CharField(max_length=10, choices=[('simple', 'Simple'), ('suite', 'Suite')])
    capacity = models.IntegerField()
    category = models.ForeignKey(Category, on_delete=models.CASCADE)

class Reservation(models.Model):
    checkin_date = models.DateField()
    checkout_date = models.DateField()

    confirmed = models.BooleanField(default=False)

    # chajra l3ila foreignKey 3la room w client
    room = models.ForeignKey(Room, on_delete=models.CASCADE)
    client = models.ForeignKey(Client, on_delete=models.CASCADE)

    # LOGIQUE DE COMPARAISON (Indispensable pour l'examen)
    def clean(self):
        super().clean() # Toujours appeler le parent
        
        # Contrainte: Date d'arrivée >= Aujourd'hui
        if self.checkin_date and self.checkin_date < date.today():
            raise ValidationError({'checkin_date': "La date d'arrivée doit être aujourd'hui ou ultérieure."})
            
        # Contrainte: Date départ >= Date arrivée
        if self.checkin_date and self.checkout_date:
            if self.checkout_date < self.checkin_date:
                raise ValidationError({'checkout_date': "La date de départ doit être postérieure ou égale à la date d'arrivée."})