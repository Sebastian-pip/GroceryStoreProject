from .models import (
    Category,
    PriceHistory,
    StockMovement,
    Product
)
from rest_framework import viewsets, permissions
from rest_framework.views import APIView
from .serializers import (
    CategorySerializer,
    ProductSerializer,
    PriceHistorySerializer,
    StockMovementSerializer
)

class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    permission_classes = [permissions.AllowAny]
    serializer_class = CategorySerializer

class ProductSerializerViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    permission_classes = [permissions.AllowAny]
    serializer_class = ProductSerializer

class PriceHistoryViewSet(viewsets.ModelViewSet):
    queryset = PriceHistory.objects.all()
    permission_classes = [permissions.AllowAny]
    serializer_class = PriceHistorySerializer

class StockMovementViewSet(viewsets.ModelViewSet):
    queryset = StockMovement.objects.all()
    permission_classes = [permissions.AllowAny]
    serializer_class = StockMovementSerializer
    