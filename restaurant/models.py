from django.db import models

# Create your models here.
from django.db import models


class Plat(models.Model):
    nom = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    prix = models.DecimalField(max_digits=6, decimal_places=2)
    image = models.ImageField(upload_to='plats/', blank=True, null=True)  # Nouveau champ

    def __str__(self):
        return self.nom

class Commande(models.Model):
    plats = models.ManyToManyField(Plat)
    date_commande = models.DateTimeField(auto_now_add=True)

    def total(self):
        return sum(plat.prix for plat in self.plats.all())

    def __str__(self):
        return f"Commande #{self.id} - {self.date_commande.strftime('%Y-%m-%d %H:%M')}"
