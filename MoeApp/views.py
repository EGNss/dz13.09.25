from django.shortcuts import render
from django.http import HttpResponse
from .models import Product, Store, Svyaz


# bread = Product.objects.create(name="Хлеб")


# magnit = Store.objects.get(name="Магнит")
# magnit_products = magnit.products.all()


# pyaterochka = Store.objects.get(name="Пятёрочка")
# cheese = Product.objects.get(name="Сыр")
# pyaterochka.products.add(cheese)


# supermarket = Store.objects.get(name="Супермаркет")
# magnit.products.set(supermarket.products.all())


# chocolate = Product.objects.get(name="Шоколад")
# for store in Store.objects.all():
#     store.products.remove(chocolate)

# magnit = Store.objects.get(name="Магнит")
# bread = Product.objects.get(name="Хлеб")
# Svyaz.objects.create(store=magnit, product=bread, quantity=50)

apples = Product.objects.create(name="Яблоки")
milk = Product.objects.create(name="Молоко")


pyaterochka = Store.objects.get(name="Пятёрочка")
Svyaz.objects.create(store=pyaterochka, product=apples, quantity=100)


magnit = Store.objects.get(name="Магнит")
Svyaz.objects.create(store=magnit, product=milk, quantity=200)


supermarket = Store.objects.get(name="Супермаркет")
Svyaz.objects.create(store=supermarket, product=apples, quantity=300)
Svyaz.objects.create(store=supermarket, product=milk, quantity=500)