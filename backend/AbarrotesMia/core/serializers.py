from rest_framework import serializers

from core.models import Category, PriceHistory, Product, StockMovement


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name']


class ProductSerializer(serializers.ModelSerializer):
    category_name = serializers.CharField(source='category.name', read_only=True)

    class Meta:
        model = Product
        fields = [
            'id', 'name', 'category', 'category_name',
            'sale_price', 'purchase_price', 'current_stock', 'min_stock',
            'unit', 'expiration_date', 'status', 'updated_at',
        ]

    def validate_sale_price(self, value):
        if value < 0:
            raise serializers.ValidationError('El precio de venta no puede ser negativo.')
        return value

    def validate_purchase_price(self, value):
        if value is not None and value < 0:
            raise serializers.ValidationError('El precio de compra no puede ser negativo.')
        return value

    def validate_current_stock(self, value):
        if value < 0:
            raise serializers.ValidationError('El stock no puede ser negativo.')
        return value


class PriceHistorySerializer(serializers.ModelSerializer):
    product_name = serializers.CharField(source='product.name', read_only=True)

    class Meta:
        model = PriceHistory
        fields = ['id', 'product', 'product_name', 'old_price', 'new_price', 'changed_at']

    def validate_old_price(self, value):
        if value < 0:
            raise serializers.ValidationError('El precio anterior no puede ser negativo.')
        return value

    def validate_new_price(self, value):
        if value < 0:
            raise serializers.ValidationError('El precio nuevo no puede ser negativo.')
        return value


class StockMovementSerializer(serializers.ModelSerializer):
    product_name = serializers.CharField(source='product.name', read_only=True)

    MOVEMENT_TYPES = ('in', 'out', 'adjustment')

    class Meta:
        model = StockMovement
        fields = ['id', 'product', 'product_name', 'movement_type', 'quantity', 'reason', 'created_at']

    def validate_movement_type(self, value):
        if value not in self.MOVEMENT_TYPES:
            raise serializers.ValidationError(
                f'Tipo de movimiento inválido. Debe ser uno de {", ".join(self.MOVEMENT_TYPES)}.'
            )
        return value

    def validate_quantity(self, value):
        if value < 0:
            raise serializers.ValidationError('La cantidad no puede ser negativa.')
        return value