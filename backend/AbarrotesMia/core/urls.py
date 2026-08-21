from rest_framework import routers
from .api import (
    CategoryViewSet,
    PriceHistoryViewSet,
    ProductViewSet,
    StockMovementViewSet
)

router = routers.DefaultRouter(trailing_slash=False)

router.register(r'categories', CategoryViewSet)
router.register(r'price-history', PriceHistoryViewSet)
router.register(r'products', ProductViewSet)
router.register(r'stock-movements', StockMovementViewSet)

urlpatterns = router.urls