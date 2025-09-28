from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework import viewsets, filters
from .models import Unit, Product, Party
from .serializers import UnitSerializer, ProductSerializer, PartySerializer

class BaseSearchMixin:
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['name','sku','code']

class UnitViewSet(BaseSearchMixin, viewsets.ModelViewSet):
    queryset = Unit.objects.all()
    serializer_class = UnitSerializer

class ProductViewSet(BaseSearchMixin, viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer

class PartyViewSet(BaseSearchMixin, viewsets.ModelViewSet):
    queryset = Party.objects.all()
    serializer_class = PartySerializer

router = DefaultRouter()
router.register(r'units', UnitViewSet)
router.register(r'products', ProductViewSet)
router.register(r'parties', PartyViewSet)
urlpatterns = router.urls
