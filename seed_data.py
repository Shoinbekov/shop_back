import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'shop_back.settings')
django.setup()

from api.models import Category, Product

# Clear existing data
Product.objects.all().delete()
Category.objects.all().delete()

# 4 Categories
categories = [
    Category(name='Электроника'),
    Category(name='Одежда'),
    Category(name='Спорт'),
    Category(name='Книги'),
]
Category.objects.bulk_create(categories)
electronics, clothes, sport, books = Category.objects.all()

# 20 Products (5 per category)
products = [
    # Электроника
    Product(name='iPhone 15', price=799.99, description='Смартфон Apple', count=50, is_active=True, category=electronics),
    Product(name='Samsung Galaxy S24', price=699.99, description='Смартфон Samsung', count=40, is_active=True, category=electronics),
    Product(name='MacBook Pro', price=1999.99, description='Ноутбук Apple M3', count=20, is_active=True, category=electronics),
    Product(name='AirPods Pro', price=249.99, description='Беспроводные наушники', count=100, is_active=True, category=electronics),
    Product(name='iPad Air', price=599.99, description='Планшет Apple', count=30, is_active=False, category=electronics),

    # Одежда
    Product(name='Nike Air Max', price=129.99, description='Кроссовки Nike', count=200, is_active=True, category=clothes),
    Product(name='Adidas Hoodie', price=79.99, description='Толстовка Adidas', count=150, is_active=True, category=clothes),
    Product(name='Levi\'s 501', price=89.99, description='Джинсы классические', count=120, is_active=True, category=clothes),
    Product(name='Zara Jacket', price=119.99, description='Куртка демисезонная', count=60, is_active=True, category=clothes),
    Product(name='H&M T-Shirt', price=19.99, description='Базовая футболка', count=300, is_active=True, category=clothes),

    # Спорт
    Product(name='Гантели 10кг', price=49.99, description='Пара гантелей', count=80, is_active=True, category=sport),
    Product(name='Беговая дорожка', price=899.99, description='Электрическая дорожка', count=10, is_active=True, category=sport),
    Product(name='Велосипед Trek', price=1299.99, description='Горный велосипед', count=15, is_active=True, category=sport),
    Product(name='Коврик для йоги', price=29.99, description='Нескользящий коврик', count=200, is_active=True, category=sport),
    Product(name='Протеин Whey', price=39.99, description='Сывороточный протеин 1кг', count=90, is_active=False, category=sport),

    # Книги
    Product(name='Чистый код', price=34.99, description='Роберт Мартин', count=50, is_active=True, category=books),
    Product(name='Python Crash Course', price=29.99, description='Eric Matthes', count=45, is_active=True, category=books),
    Product(name='Властелин колец', price=24.99, description='Дж. Р. Р. Толкин', count=70, is_active=True, category=books),
    Product(name='Думай и богатей', price=14.99, description='Наполеон Хилл', count=100, is_active=True, category=books),
    Product(name='Django для профи', price=39.99, description='William S. Vincent', count=35, is_active=True, category=books),
]
Product.objects.bulk_create(products)

print(f'✅ Создано категорий: {Category.objects.count()}')
print(f'✅ Создано продуктов: {Product.objects.count()}')
for cat in Category.objects.all():
    print(f'   {cat.name}: {cat.products.count()} товаров')
