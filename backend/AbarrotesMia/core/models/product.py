from django.db import models
from .category import Category

class Product(models.Model):
    name = models.CharField(max_length=200)
    category = models.ForeignKey(Category, models.SET_NULL, blank=True, null=True)
    sale_price = models.DecimalField(max_digits=10, decimal_places=2)
    purchase_price = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    current_stock = models.IntegerField(default=0)
    min_stock = models.IntegerField(default=5)
    unit = models.CharField(max_length=30, blank=True, null=True, default='unit')
    is_active = models.BooleanField(default=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'products'
