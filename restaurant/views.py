from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect
from .models import Plat, Commande

def menu(request):
    plats = Plat.objects.all()
    return render(request, 'restaurant/menu.html', {'plats': plats})

def nouvelle_commande(request):
    plats = Plat.objects.all()
    if request.method == 'POST':
        plats_choisis = request.POST.getlist('plats')
        if plats_choisis:
            commande = Commande.objects.create()
            commande.plats.set(plats_choisis)
            return redirect('confirmation', commande_id=commande.id)
    return render(request, 'restaurant/commande.html', {'plats': plats})

def confirmation(request, commande_id):
    commande = Commande.objects.get(id=commande_id)
    return render(request, 'restaurant/confirmation.html', {'commande': commande})
