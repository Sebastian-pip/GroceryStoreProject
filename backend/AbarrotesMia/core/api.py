from .models import (
    Category,
    PriceHistory,
    StockMovement,
    Product
)
from django.db.models import Q
from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from .serializers import (
    CategorySerializer,
    ProductSerializer,
    PriceHistorySerializer,
    StockMovementSerializer
)
from rest_framework.decorators import action
from decimal import Decimal, InvalidOperation

class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    permission_classes = (IsAuthenticated, )
    serializer_class = CategorySerializer

class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    permission_classes = (IsAuthenticated, )
    serializer_class = ProductSerializer
    def get_queryset(self):
        qs = Product.objects.filter(status=True)
        search = self.request.query_params.get('search', None)
        category = self.request.query_params.get('category', None)
        if search:
            qs = qs.filter(
                Q(name__icontains=search)
            )
        if category:
            qs = qs.filter(category_id=category)
        return qs.order_by('-id')
        
    @action(detail=True, methods=['patch'], url_path='price')
    def update_price(self, request, pk=None):
        product = self.get_object()
        new_price = request.data.get('sale_price')

        if new_price is None:
            return Response({'error': 'sale_price es requerido.'}, status=status.HTTP_400_BAD_REQUEST)
        try:
            new_price = Decimal(new_price)
        except(InvalidOperation, TypeError, ValueError):
            return Response({'error': 'sale_price debe ser Un número válido'}, status=status.HTTP_400_BAD_REQUEST)
        if new_price < 0:
            return Response({'error': 'sale_price no puede ser negativo'}, status=status.HTTP_400_BAD_REQUEST)
        if new_price != product.sale_price:
            PriceHistory.objects.create(
                product=product,
                old_price=product.sale_price,
                new_price=new_price,
            )
            product.sale_price = new_price
            product.save()

        return Response(ProductSerializer(product).data)

    @action(detail=True, methods=['post'], url_path='stock')
    def add_stock_movement(self, request, pk=None):
        product = self.get_object()
        movement_type = request.data.get('movement_type')
        quantity = request.data.get('quantity')
        reason = request.data.get('reason', '')

        valid_types = ('in', 'out', 'adjustment')
        if movement_type not in valid_types:
            return Response({'error': 'valid_type no es válido'}, status=status.HTTP_400_BAD_REQUEST)
        try:
            quantity = int(quantity)
        except(TypeError, ValueError):
            return Response({'error': 'quantity debe ser un número entero'}, status=status.HTTP_400_BAD_REQUEST)
        if quantity < 0:
            return Response({'error': 'quantity no debe ser un número negativo'}, status=status.HTTP_400_BAD_REQUEST)
        if movement_type == 'in':
            product.current_stock += quantity
        elif movement_type == 'out':
            if quantity > product.current_stock:
                return Response({'error': 'quantity no puede ser mayor al stock actual'}, status=status.HTTP_400_BAD_REQUEST)
            else:
                product.current_stock -= quantity
        else:
            product.current_stock = quantity
        product.save()
        StockMovement.objects.create(
            product = product,
            movement_type = movement_type,
            quantity = quantity,
            reason = reason
        )
        return Response(ProductSerializer(product).data)

class PriceHistoryViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = PriceHistory.objects.all()
    permission_classes = (IsAuthenticated, )
    serializer_class = PriceHistorySerializer
    def get_queryset(self):
        qs = PriceHistory.objects
        search = self.request.query_params.get('search', None)
        category = self.request.query_params.get('category', None)
        product = self.request.query_params.get('product', None)
        if search:
            qs = qs.filter(
                Q(product__name__icontains=search)
            )
        if category:
            qs = qs.filter(product__category_id=category)
        if product:
            qs=qs.filter(product_id=product)
        return qs.order_by('-changed_at')

class StockMovementViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = StockMovement.objects.all()
    permission_classes = (IsAuthenticated, )
    serializer_class = StockMovementSerializer
    def get_queryset(self):
        qs = StockMovement.objects
        search = self.request.query_params.get('search', None)
        product = self.request.query_params.get('product', None)
        movement_type = self.request.query_params.get('movement_type', None)
        if search:
            qs = qs.filter(
                Q(product__name__icontains=search)
            )
        if product:
            qs=qs.filter(product_id=product)
        if movement_type:
            qs=qs.filter(movement_type=movement_type)
        return qs.order_by('-created_at')
