from django.contrib import admin

# Register your models here.
from .models import Room, Reservation

# Filtre personnalisé pour le nombre de réservations
class ReservationCountFilter(admin.SimpleListFilter):
    title = 'Nombre de réservations'
    parameter_name = 'res_count'

    def lookups(self, request, model_admin):
        return (
            ('none', 'Pas de réservation'),
            ('has', 'Il y a des réservations'),
        )

    def queryset(self, request, queryset):
        if self.value() == 'none':
            return queryset.filter(reservations__isnull=True)
        if self.value() == 'has':
            # Utilise le related_name 'reservations' pour vérifier l'existence
            return queryset.filter(reservations__isnull=False).distinct()

@admin.register(Room)
class RoomAdmin(admin.ModelAdmin):
    # Affichage sauf dates auto
    list_display = [f.name for f in Room._meta.fields if f.name not in ['created_at', 'updated_at']]
    # Pagination
    list_per_page = 3
    # Recherche
    search_fields = ('room_type',)
    # Filtres latéraux
    list_filter = ('room_type', 'category', ReservationCountFilter)
    # Autocomplétion pour la catégorie (nécessite search_fields dans CategoryAdmin)
    autocomplete_fields = ['category']

@admin.register(Reservation)
class ReservationAdmin(admin.ModelAdmin):
    # Champs demandés : Id, client, room, checkin_date
    list_display = ('id', 'client', 'room', 'checkin_date')