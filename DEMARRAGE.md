# Gestion du Personnel et des Congés — Django

## Prérequis
- Python 3.10+
- MySQL (via XAMPP ou MySQL 8.2 standalone)

## Installation

### 1. Installer les dépendances Python
```bash
pip install -r requirements.txt
```

### 2. Démarrer MySQL
- **XAMPP** : Ouvrir XAMPP Control Panel → cliquer **Start** à côté de MySQL
- **MySQL standalone** : démarrer le service MySQL depuis les Services Windows

### 3. Créer la base de données
Dans MySQL Workbench ou le MySQL Command Line Client :
```sql
CREATE DATABASE gestion_conges_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

### 4. Configurer le mot de passe MySQL
Ouvrir `conge_project/settings.py` et adapter :
```python
'USER': 'root',
'PASSWORD': 'ton_mot_de_passe',  # laisser '' si pas de mot de passe (XAMPP par défaut)
```

### 5. Appliquer les migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. Créer les rôles système
```bash
python manage.py createsystemroles
```

### 7. Créer un superadmin
```bash
python manage.py createsuperuser
```

### 8. Lancer le serveur
```bash
python manage.py runserver
```

## Accès
- Application : http://127.0.0.1:8000
- Admin Django : http://127.0.0.1:8000/admin

## Rôles disponibles
| Rôle     | Permissions |
|----------|-------------|
| Employé  | Créer/voir ses propres demandes de congé |
| RH       | Valider/refuser toutes les demandes, gérer les employés et services |
| Manager  | Voir la liste des employés et les congés en cours |
| Admin    | Accès complet via l'interface admin Django |

## Structure du projet
```
conge_project/
├── accounts/        → Authentification, profil utilisateur, rôles
│   └── management/commands/createsystemroles.py
├── personnel/       → Employés, services, demandes de congé
├── templates/       → Tous les templates HTML Bootstrap 5
├── static/          → Fichiers statiques
└── media/           → Photos de profil uploadées
```
