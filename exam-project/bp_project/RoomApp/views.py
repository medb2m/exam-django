from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from .models import Room

# Create your views here.
# 1. Liste des chambres triée par capacité (Figure 1)
def room_list(request):
    # On récupère toutes les chambres triées par capacité croissante
    rooms = Room.objects.all().order_by('capacity')
    return render(request, 'rooms/room_list.html', {'rooms': rooms})

# 3. Détails de la chambre et ses réservations (Figure 3)
def room_detail(request, pk):
    room = get_object_or_404(Room, pk=pk)
    # On accède aux réservations via le related_name 'reservations'
    return render(request, 'rooms/room_detail.html', {'room': room})

# 4 & 5. Authentification (Figure 4 & 5)
def login_view(request):
    if request.method == 'POST':
        u = request.POST.get('username')
        p = request.POST.get('password')
        user = authenticate(username=u, password=p)
        if user:
            login(request, user)
            return redirect('room_list')
        messages.error(request, "Identifiants invalides")
    return render(request, 'registration/login.html')

def logout_view(request):
    logout(request)
    return redirect('room_list')