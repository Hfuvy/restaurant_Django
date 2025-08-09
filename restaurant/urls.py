from django.urls import path
from . import views

urlpatterns = [
    path('', views.menu, name='menu'),
    path('commande/', views.nouvelle_commande, name='commande'),
    path('confirmation/<int:commande_id>/', views.confirmation, name='confirmation'),
]
