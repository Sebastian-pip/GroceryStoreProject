from django.db import models
from .product import Product

class StockMovements(models.Model):
    product = models.ForeignKey(Product, models.CASCADE)
    movement_type = models.CharField(max_length=20)
    quantity = models.IntegerField()
    reason = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'stock_movements'