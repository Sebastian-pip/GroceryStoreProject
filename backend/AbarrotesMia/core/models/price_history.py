from django.db import models
from .product import Product

class PriceHistory(models.Model):
    product = models.ForeignKey(Product, models.CASCADE)
    old_price = models.DecimalField(max_digits=10, decimal_places=2)
    new_price = models.DecimalField(max_digits=10, decimal_places=2)
    changed_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'price_history'

    def __str__(self):
        return f"{self.product}: {self.old_price} -> {self.new_price}"