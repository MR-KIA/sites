from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework import viewsets
from .serializers import InvoiceSerializer, PaymentSerializer, ChequeSerializer
from .models import Invoice, Payment, Cheque

class InvoiceViewSet(viewsets.ModelViewSet):
    queryset = Invoice.objects.all()
    serializer_class = InvoiceSerializer

class PaymentViewSet(viewsets.ModelViewSet):
    queryset = Payment.objects.all()
    serializer_class = PaymentSerializer

class ChequeViewSet(viewsets.ModelViewSet):
    queryset = Cheque.objects.all()
    serializer_class = ChequeSerializer

router = DefaultRouter()
router.register(r'invoices', InvoiceViewSet)
router.register(r'payments', PaymentViewSet)
router.register(r'cheques', ChequeViewSet)
urlpatterns = router.urls
