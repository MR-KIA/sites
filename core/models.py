from django.db import models
from django.contrib.auth.models import AbstractUser
from simple_history.models import HistoricalRecords

class User(AbstractUser):
    display_name = models.CharField(max_length=150, blank=True)
    history = HistoricalRecords()

class Unit(models.Model):
    name = models.CharField(max_length=50)
    ratio_to_base = models.DecimalField(max_digits=18, decimal_places=6, default=1)
    is_base = models.BooleanField(default=False)
    def __str__(self): return self.name

class Product(models.Model):
    sku = models.CharField(max_length=64, unique=True)
    name = models.CharField(max_length=255)
    base_unit = models.ForeignKey(Unit, on_delete=models.PROTECT, related_name='products')
    sale_price = models.DecimalField(max_digits=18, decimal_places=2, default=0)
    purchase_price = models.DecimalField(max_digits=18, decimal_places=2, default=0)
    is_active = models.BooleanField(default=True)
    history = HistoricalRecords()
    def __str__(self): return f"{self.sku} - {self.name}"

class Party(models.Model):
    CUSTOMER='customer'; SUPPLIER='supplier'
    TYPES=[(CUSTOMER,'مشتری'),(SUPPLIER,'تامین‌کننده')]
    code = models.CharField(max_length=32, unique=True)
    name = models.CharField(max_length=255)
    type = models.CharField(max_length=16, choices=TYPES)
    phone = models.CharField(max_length=32, blank=True)
    address = models.TextField(blank=True)
    opening_balance = models.DecimalField(max_digits=18, decimal_places=2, default=0)
    history = HistoricalRecords()
    def __str__(self): return f"{self.code} - {self.name}"

class InventoryTransaction(models.Model):
    IN='in'; OUT='out'
    TYPES=[(IN,'ورودی'),(OUT,'خروجی')]
    product = models.ForeignKey(Product, on_delete=models.PROTECT)
    unit = models.ForeignKey(Unit, on_delete=models.PROTECT)
    quantity = models.DecimalField(max_digits=18, decimal_places=6)
    type = models.CharField(max_length=8, choices=TYPES)
    doc_type = models.CharField(max_length=32)
    doc_id = models.CharField(max_length=64)
    date = models.DateTimeField(auto_now_add=True)
    history = HistoricalRecords()
    class Meta: indexes=[models.Index(fields=['product','date'])]
