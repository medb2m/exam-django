from django.shortcuts import render, get_object_or_404, redirect


from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from .models import Vehicule

# Create your views here.
# 1. Liste des chambres triée par capacité (Figure 1)
def vehicule_list(request):
    # On récupère toutes les chambres triées par capacité croissante
    vehicules = Vehicule.objects.all().order_by('capacity')
    return render(request, 'vehicules/vehicule_list.html', {'vehicules': vehicules})

# 3. Détails de la chambre et ses réservations (Figure 3)
def vehicule_detail(request, pk):
    vehicule = get_object_or_404(Vehicule, pk=pk)
    # On accède aux réservations via le related_name 'reservations'
    return render(request, 'vehicules/vehicule_detail.html', {'vehicule': vehicule})

# 4 & 5. Authentification (Figure 4 & 5)
def login_view(request):
    if request.method == 'POST':
        u = request.POST.get('username')
        p = request.POST.get('password')
        user = authenticate(username=u, password=p)
        if user:
            login(request, user)
            return redirect('vehicule_list')
        messages.error(request, "Identifiants invalides")
    return render(request, 'registration/login.html')

def logout_view(request):
    logout(request)
    return redirect('vehicule_list')