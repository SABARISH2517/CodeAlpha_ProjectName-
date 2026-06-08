"""
Run this script to populate the database with sample data.
Usage: python seed_data.py
"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'settings')
django.setup()

from django.contrib.auth.models import User
from store.models import Category, Product, UserProfile

print("🌱 Seeding database...")

# Categories
cats = ['Electronics', 'Clothing', 'Books', 'Home & Garden', 'Sports']
cat_objs = {}
for name in cats:
    slug = name.lower().replace(' & ', '-').replace(' ', '-')
    cat, _ = Category.objects.get_or_create(name=name, slug=slug)
    cat_objs[name] = cat
    print(f"  ✓ Category: {name}")

# Products
products = [
    ('Wireless Bluetooth Headphones', 'Electronics', 89.99, 25, 'Premium sound quality with 30-hour battery life and active noise cancellation. Perfect for music lovers and remote workers alike.'),
    ('Smart Watch Pro', 'Electronics', 199.99, 15, 'Track your fitness, receive notifications, and stay connected with this feature-packed smartwatch. Water resistant up to 50m.'),
    ('USB-C Hub 7-in-1', 'Electronics', 39.99, 50, 'Expand your laptop connectivity with HDMI, USB 3.0 ports, SD card reader, and USB-C power delivery.'),
    ('Classic Denim Jacket', 'Clothing', 59.99, 30, 'Timeless denim jacket with a relaxed fit. Made from 100% cotton denim, perfect for casual everyday wear.'),
    ('Running Sneakers', 'Clothing', 79.99, 20, 'Lightweight and breathable running shoes with responsive cushioning. Ideal for daily training and long runs.'),
    ('Graphic Tee - Urban Vibes', 'Clothing', 24.99, 100, 'Soft cotton graphic tee with artistic urban design. Pre-shrunk and machine washable.'),
    ('Python Programming Masterclass', 'Books', 34.99, 200, 'Comprehensive guide from beginner to advanced Python. Includes 500+ exercises and real-world project tutorials.'),
    ('Clean Code Principles', 'Books', 29.99, 150, 'Learn to write maintainable, readable, and efficient code. Essential reading for every software developer.'),
    ('The Design of Everyday Things', 'Books', 19.99, 80, 'A fascinating exploration of how design shapes our interaction with the world around us.'),
    ('Indoor Plant Set (3 pcs)', 'Home & Garden', 44.99, 35, 'Beautiful set of 3 low-maintenance indoor plants: pothos, snake plant, and ZZ plant. Includes ceramic pots.'),
    ('Scented Candle Collection', 'Home & Garden', 27.99, 60, 'Set of 4 long-lasting soy wax candles in lavender, vanilla, sandalwood, and citrus scents.'),
    ('Yoga Mat Premium', 'Sports', 49.99, 40, 'Extra-thick 6mm non-slip yoga mat with carrying strap. Eco-friendly TPE material, sweat-resistant.'),
    ('Resistance Bands Set', 'Sports', 22.99, 75, 'Set of 5 resistance bands with different tension levels. Great for strength training and physical therapy.'),
    ('Water Bottle Insulated 1L', 'Sports', 32.99, 90, 'Double-wall vacuum insulated stainless steel bottle. Keeps drinks cold 24 hours, hot 12 hours.'),
]

for name, cat_name, price, stock, desc in products:
    slug = name.lower().replace(' ', '-').replace('(', '').replace(')', '').replace(',', '').replace("'", '')
    slug = slug[:50]
    prod, created = Product.objects.get_or_create(
        slug=slug,
        defaults={
            'name': name,
            'category': cat_objs[cat_name],
            'price': price,
            'stock': stock,
            'description': desc,
            'is_active': True,
        }
    )
    if created:
        print(f"  ✓ Product: {name} (${price})")

# Admin user
if not User.objects.filter(username='admin').exists():
    admin = User.objects.create_superuser('admin', 'admin@shopalpha.com', 'admin123')
    UserProfile.objects.create(user=admin)
    print("  ✓ Admin user created (username: admin, password: admin123)")

# Demo user
if not User.objects.filter(username='demo').exists():
    demo = User.objects.create_user('demo', 'demo@shopalpha.com', 'demo123', first_name='Demo', last_name='User')
    UserProfile.objects.create(user=demo, phone='+91 98765 43210', address='123 Main St, Madurai, Tamil Nadu 625001')
    print("  ✓ Demo user created (username: demo, password: demo123)")

print("\n✅ Database seeded successfully!")
print("\n📋 Quick Start:")
print("   python manage.py runserver")
print("   Open http://127.0.0.1:8000")
print("   Admin: http://127.0.0.1:8000/admin (admin/admin123)")
print("   Demo login: demo / demo123")
