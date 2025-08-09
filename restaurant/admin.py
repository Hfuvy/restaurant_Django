from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Plat, Commande

admin.site.register(Plat)
admin.site.register(Commande)
