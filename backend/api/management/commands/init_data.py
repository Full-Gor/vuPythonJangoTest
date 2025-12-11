from django.core.management.base import BaseCommand
from api.models import User, Category, Product


class Command(BaseCommand):
    help = 'Initialize database with sample data'

    def handle(self, *args, **options):
        # Create admin user
        if not User.objects.filter(username='admin').exists():
            User.objects.create_superuser(username='admin', password='admin123')
            self.stdout.write(self.style.SUCCESS('Admin user created: admin / admin123'))

        # Create categories
        categories_data = [
            {'name': 'Électronique', 'description': 'Smartphones, tablettes, ordinateurs et accessoires high-tech', 'image': 'https://images.unsplash.com/photo-1498049794561-7780e7231661?w=400'},
            {'name': 'Vêtements', 'description': 'Mode homme, femme et enfant', 'image': 'https://images.unsplash.com/photo-1445205170230-053b83016050?w=400'},
            {'name': 'Maison', 'description': 'Décoration, meubles et équipements pour la maison', 'image': 'https://images.unsplash.com/photo-1484101403633-562f891dc89a?w=400'},
            {'name': 'Sports', 'description': 'Équipements sportifs et vêtements de sport', 'image': 'https://images.unsplash.com/photo-1461896836934- voices-in-ai?w=400'},
            {'name': 'Livres', 'description': 'Romans, BD, mangas et livres éducatifs', 'image': 'https://images.unsplash.com/photo-1495446815901-a7297e633e8d?w=400'},
        ]

        categories = {}
        for cat_data in categories_data:
            cat, created = Category.objects.get_or_create(
                name=cat_data['name'],
                defaults={'description': cat_data['description'], 'image': cat_data['image']}
            )
            categories[cat_data['name']] = cat
            if created:
                self.stdout.write(f'Category created: {cat.name}')

        # Create products
        products_data = [
            # Électronique (6 products)
            {'name': 'Smartphone Pro X', 'description': 'Smartphone dernière génération avec écran AMOLED 6.7 pouces, 128GB de stockage', 'price': 899.99, 'category': 'Électronique', 'stock': 50, 'image': 'https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?w=400'},
            {'name': 'Laptop UltraBook', 'description': 'Ordinateur portable léger et puissant, processeur i7, 16GB RAM, SSD 512GB', 'price': 1299.99, 'category': 'Électronique', 'stock': 30, 'image': 'https://images.unsplash.com/photo-1496181133206-80ce9b88a853?w=400'},
            {'name': 'Écouteurs Wireless', 'description': 'Écouteurs sans fil avec réduction de bruit active, 24h d\'autonomie', 'price': 199.99, 'category': 'Électronique', 'stock': 100, 'image': 'https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=400'},
            {'name': 'Tablette Tab S', 'description': 'Tablette 10.5 pouces, idéale pour le divertissement et la productivité', 'price': 449.99, 'category': 'Électronique', 'stock': 40, 'image': 'https://images.unsplash.com/photo-1544244015-0df4b3ffc6b0?w=400'},
            {'name': 'Montre Connectée', 'description': 'Smartwatch avec suivi santé, GPS et notifications', 'price': 299.99, 'category': 'Électronique', 'stock': 75, 'image': 'https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=400'},
            {'name': 'Caméra Action 4K', 'description': 'Caméra étanche pour capturer vos aventures en 4K', 'price': 349.99, 'category': 'Électronique', 'stock': 25, 'image': 'https://images.unsplash.com/photo-1502920917128-1aa500764cbd?w=400'},

            # Vêtements (6 products)
            {'name': 'Veste en Jean', 'description': 'Veste en jean classique, coupe moderne, disponible en plusieurs tailles', 'price': 79.99, 'category': 'Vêtements', 'stock': 60, 'image': 'https://images.unsplash.com/photo-1576995853123-5a10305d93c0?w=400'},
            {'name': 'T-shirt Premium', 'description': 'T-shirt 100% coton bio, confortable et durable', 'price': 29.99, 'category': 'Vêtements', 'stock': 200, 'image': 'https://images.unsplash.com/photo-1521572163474-6864f9cf17ab?w=400'},
            {'name': 'Jean Slim Fit', 'description': 'Jean coupe slim, denim stretch pour un confort optimal', 'price': 69.99, 'category': 'Vêtements', 'stock': 80, 'image': 'https://images.unsplash.com/photo-1542272604-787c3835535d?w=400'},
            {'name': 'Sneakers Urban', 'description': 'Baskets tendance, semelle confortable, style urbain', 'price': 119.99, 'category': 'Vêtements', 'stock': 45, 'image': 'https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=400'},
            {'name': 'Pull en Laine', 'description': 'Pull chaud en laine mérinos, parfait pour l\'hiver', 'price': 89.99, 'category': 'Vêtements', 'stock': 35, 'image': 'https://images.unsplash.com/photo-1434389677669-e08b4cac3105?w=400'},
            {'name': 'Robe Élégante', 'description': 'Robe de soirée élégante, coupe flatteuse', 'price': 149.99, 'category': 'Vêtements', 'stock': 25, 'image': 'https://images.unsplash.com/photo-1595777457583-95e059d581b8?w=400'},

            # Maison (6 products)
            {'name': 'Lampe Design', 'description': 'Lampe de bureau LED design, luminosité réglable', 'price': 59.99, 'category': 'Maison', 'stock': 50, 'image': 'https://images.unsplash.com/photo-1507473885765-e6ed057f782c?w=400'},
            {'name': 'Coussin Déco', 'description': 'Coussin décoratif 45x45cm, housse lavable', 'price': 24.99, 'category': 'Maison', 'stock': 150, 'image': 'https://images.unsplash.com/photo-1584100936595-c0654b55a2e2?w=400'},
            {'name': 'Miroir Mural', 'description': 'Miroir rond avec cadre en bois naturel', 'price': 89.99, 'category': 'Maison', 'stock': 30, 'image': 'https://images.unsplash.com/photo-1618220179428-22790b461013?w=400'},
            {'name': 'Vase Céramique', 'description': 'Vase artisanal en céramique, fait main', 'price': 44.99, 'category': 'Maison', 'stock': 40, 'image': 'https://images.unsplash.com/photo-1578500494198-246f612d3b3d?w=400'},
            {'name': 'Tapis Berbère', 'description': 'Tapis style berbère 120x170cm, doux et résistant', 'price': 179.99, 'category': 'Maison', 'stock': 20, 'image': 'https://images.unsplash.com/photo-1531835551805-16d864c8d311?w=400'},
            {'name': 'Horloge Murale', 'description': 'Horloge murale minimaliste, silencieuse', 'price': 39.99, 'category': 'Maison', 'stock': 55, 'image': 'https://images.unsplash.com/photo-1563861826100-9cb868fdbe1c?w=400'},

            # Sports (6 products)
            {'name': 'Tapis de Yoga', 'description': 'Tapis antidérapant 6mm, parfait pour yoga et pilates', 'price': 34.99, 'category': 'Sports', 'stock': 80, 'image': 'https://images.unsplash.com/photo-1601925260368-ae2f83cf8b7f?w=400'},
            {'name': 'Haltères Set', 'description': 'Set de 2 haltères ajustables 2-10kg chacun', 'price': 89.99, 'category': 'Sports', 'stock': 40, 'image': 'https://images.unsplash.com/photo-1534438327276-14e5300c3a48?w=400'},
            {'name': 'Ballon Football', 'description': 'Ballon officiel taille 5, cousu main', 'price': 29.99, 'category': 'Sports', 'stock': 100, 'image': 'https://images.unsplash.com/photo-1614632537197-38a17061c2bd?w=400'},
            {'name': 'Raquette Tennis', 'description': 'Raquette légère, idéale pour joueurs intermédiaires', 'price': 159.99, 'category': 'Sports', 'stock': 25, 'image': 'https://images.unsplash.com/photo-1622279457486-62dcc4a431d6?w=400'},
            {'name': 'Sac de Sport', 'description': 'Grand sac de sport avec compartiment chaussures', 'price': 49.99, 'category': 'Sports', 'stock': 60, 'image': 'https://images.unsplash.com/photo-1553062407-98eeb64c6a62?w=400'},
            {'name': 'Bouteille Isotherme', 'description': 'Gourde 750ml, garde au froid 24h ou au chaud 12h', 'price': 24.99, 'category': 'Sports', 'stock': 120, 'image': 'https://images.unsplash.com/photo-1602143407151-7111542de6e8?w=400'},

            # Livres (6 products)
            {'name': 'Le Petit Prince', 'description': 'Le classique d\'Antoine de Saint-Exupéry, édition illustrée', 'price': 12.99, 'category': 'Livres', 'stock': 100, 'image': 'https://images.unsplash.com/photo-1544947950-fa07a98d237f?w=400'},
            {'name': 'Guide Développement Web', 'description': 'Apprenez HTML, CSS et JavaScript de A à Z', 'price': 39.99, 'category': 'Livres', 'stock': 45, 'image': 'https://images.unsplash.com/photo-1532012197267-da84d127e765?w=400'},
            {'name': 'Roman Policier', 'description': 'Thriller palpitant du best-seller du moment', 'price': 19.99, 'category': 'Livres', 'stock': 75, 'image': 'https://images.unsplash.com/photo-1512820790803-83ca734da794?w=400'},
            {'name': 'Manga One Piece Tome 1', 'description': 'Premier tome de la saga légendaire', 'price': 6.99, 'category': 'Livres', 'stock': 200, 'image': 'https://images.unsplash.com/photo-1618519764620-7403abdbdfe9?w=400'},
            {'name': 'Livre de Cuisine', 'description': '100 recettes faciles pour tous les jours', 'price': 24.99, 'category': 'Livres', 'stock': 55, 'image': 'https://images.unsplash.com/photo-1490633874781-1c63cc424610?w=400'},
            {'name': 'Atlas du Monde', 'description': 'Atlas géographique complet avec cartes détaillées', 'price': 34.99, 'category': 'Livres', 'stock': 30, 'image': 'https://images.unsplash.com/photo-1524995997946-a1c2e315a42f?w=400'},
        ]

        for prod_data in products_data:
            category = categories[prod_data['category']]
            product, created = Product.objects.get_or_create(
                name=prod_data['name'],
                defaults={
                    'description': prod_data['description'],
                    'price': prod_data['price'],
                    'category': category,
                    'stock': prod_data['stock'],
                    'image': prod_data['image']
                }
            )
            if created:
                self.stdout.write(f'Product created: {product.name}')

        self.stdout.write(self.style.SUCCESS('Database initialized successfully!'))
