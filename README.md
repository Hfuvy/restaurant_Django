# MyRestaurant - Gestion de restaurant avec Django & Bootstrap

Un projet Django simple pour gérer un restaurant :  
- Gestion des plats depuis l’admin  
- Affichage du menu en public avec Bootstrap  
- Prise de commande basique  
- Confirmation de commande  
- Gestion des images de plats

---

## nstallation

### 1. Cloner le dépôt
```bash
git clone https://github.com/tonpseudo/myrestaurant.git
cd myrestaurant


2. Créer un environnement virtuel

python -m venv venv
source venv/bin/activate   # sous Windows : venv\Scripts\activate
3. Installer les dépendances

pip install -r requirements.txt
4. Configurer la base de donnéespython manage.py makemigrations
python manage.py migrate

5. Créer un superutilisateur
python manage.py createsuperuser
Utilise ce compte pour te connecter à /admin/ et gérer les plats.

6. Lancer le serveur
python manage.py runserver
Ouvre : http://127.0.0.1:8000



myrestaurant/
│
├── restaurant/        # App principale
│   ├── models.py       # Modèles Plat & Commande
│   ├── views.py        # Vues pour menu et commandes
│   ├── templates/      # Templates HTML (Bootstrap)
│   └── admin.py        # Configuration admin
│
├── media/              # Images uploadées (plats)
├── static/             # Fichiers CSS/JS
├── db.sqlite3          # Base de données SQLite
├── requirements.txt    # Dépendances Python
└── README.md           # Documentation du projet

Technologies utilisées
Django (Backend)

Bootstrap 5 (Frontend)

SQLite (Base de données par défaut)
