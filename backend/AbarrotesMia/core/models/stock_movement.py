from django.db import models
from .product import Product

class StockMovement(models.Model):
    product = models.ForeignKey(Product, models.CASCADE)
    movement_type = models.CharField(max_length=20)
    quantity = models.IntegerField()
    reason = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'stock_movements'

    def __str__(self):
        return f"{self.movement_type} {self.quantity} - {self.product}"

    def save(self, *args, **kwargs):
        product = self.product
        if self.movement_type == 'in':
            product.current_stock += self.quantity
        elif self.movement_type == 'out':
            product.current_stock -= self.quantity
        elif self.movement_type == 'adjustment':
            product.current_stock = self.quantity
        product.save(update_fields=['current_stock'])
        super().save(*args, **kwargs)