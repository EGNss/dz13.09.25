from django.db import models

class Product(models.Model):
    name = models.CharField(max_length=100)

class Store(models.Model):
    name = models.CharField(max_length=100)
    products = models.ManyToManyField(Product)


class Svyaz(models.Model):
    store = models.ForeignKey(Store, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField()
