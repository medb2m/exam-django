from django.db import models

# Create your models here.
from django.core.validators import RegexValidator, MinLengthValidator, MinValueValidator
from django.core.exceptions import ValidationError
from datetime import date

from ClientApp.models import Client
from CategoryApp.models import Category

#from VehiculeApp.models import Vehicule


# Create your models here.
# 1. Validateur personnalisé pour l'Email
def validate_gmail(value):
    if not value.endswith('@gmail.com'):
        raise ValidationError("Veuillez entrer une adresse email gmail.com")
    
class Vehicule(models.Model):
    plate_number = models.CharField(max_length=12,
                                    validators=[RegexValidator(regex=r'^\d{3}-TUN-\d{4}$', message="Le numéro de la plaque n'est pas valide.")])
    vehicule_type = models.CharField(max_length=10, choices=[('economique', 'economique'), ('luxe', 'luxe')])
    capacity = models.IntegerField()
    price_per_day = models.DecimalField(max_digits=5, decimal_places=5)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)



class Reservation(models.Model):
    pickup_date = models.DateField()
    return_date = models.DateField()

    confirmed = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    # chajra l3ila foreignKey 
    vehicule = models.ForeignKey(Vehicule, on_delete=models.CASCADE, related_name='vehicule')
    client = models.ForeignKey(Client, on_delete=models.CASCADE , related_name='client')

    # LOGIQUE DE COMPARAISON (Indispensable pour l'examen)
    def clean(self):
        super().clean() # Toujours appeler le parent
        
        # Contrainte: Date d'arrivée >= Aujourd'hui
        if self.pickup_date and self.pickup_date < date.today():
            raise ValidationError({'pickup_date': "La date doit être aujourd'hui ou ultérieure."})
            
        # Contrainte: Date départ >= Date arrivée
        if self.pickup_date and self.return_date:
            if self.return_date < self.pickup_date:
                raise ValidationError({'return_date': "La date doit être postérieure ou égale à la date d'arrivée."})