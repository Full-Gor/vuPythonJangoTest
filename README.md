# E-Shop - Site E-commerce Vue.js + Django

Site e-commerce complet avec Vue.js 3 (frontend) et Django REST Framework (backend).

## Fonctionnalités

- **Authentification** : Inscription et connexion avec pseudo/mot de passe (sans email)
- **Catalogue** : 30 produits répartis dans 5 catégories
- **Panier** : Ajout, modification de quantité, suppression
- **Favoris** : Liste de favoris personnelle
- **Commandes** : Passage de commande avec suivi du statut
- **Contact** : Formulaire de contact
- **Dashboard Admin** : Gestion complète (produits, catégories, commandes, utilisateurs, messages)

## Structure du projet

```
├── backend/          # API Django
│   ├── api/          # Application principale
│   └── backend/      # Configuration Django
├── frontend/         # Application Vue.js
│   └── src/
│       ├── views/    # Pages
│       ├── stores/   # Stores Pinia
│       └── router/   # Routes
```

## Installation et démarrage

### Backend (Django)

```bash
cd backend

# Installer les dépendances Python (si nécessaire)
pip install django djangorestframework django-cors-headers

# Exécuter les migrations
python manage.py migrate

# Charger les données initiales (30 produits, 5 catégories, admin)
python manage.py init_data

# Démarrer le serveur
python manage.py runserver
```

### Frontend (Vue.js)

```bash
cd frontend

# Installer les dépendances
npm install

# Démarrer le serveur de développement
npm run dev
```

## Accès

- **Frontend** : http://localhost:3000
- **Backend API** : http://localhost:8000/api/

## Compte Admin

- **Pseudo** : admin
- **Mot de passe** : admin123

## API Endpoints

### Authentification
- `POST /api/auth/register/` - Inscription
- `POST /api/auth/login/` - Connexion
- `POST /api/auth/logout/` - Déconnexion
- `GET /api/auth/user/` - Utilisateur courant

### Produits et Catégories
- `GET /api/products/` - Liste des produits
- `GET /api/products/{id}/` - Détail produit
- `GET /api/categories/` - Liste des catégories

### Panier
- `GET /api/cart/` - Mon panier
- `POST /api/cart/` - Ajouter au panier
- `DELETE /api/cart/{id}/` - Supprimer du panier
- `DELETE /api/cart/clear/` - Vider le panier

### Favoris
- `GET /api/favorites/` - Mes favoris
- `POST /api/favorites/` - Ajouter aux favoris
- `DELETE /api/favorites/remove/` - Retirer des favoris

### Commandes
- `GET /api/orders/` - Mes commandes
- `POST /api/orders/` - Passer commande

### Contact
- `POST /api/contact/` - Envoyer un message

### Admin
- `GET /api/admin/stats/` - Statistiques
- `GET /api/admin/users/` - Liste utilisateurs

## Technologies

- **Frontend** : Vue.js 3, Vite, Pinia, Vue Router, Axios
- **Backend** : Django 5, Django REST Framework
- **Base de données** : SQLite
