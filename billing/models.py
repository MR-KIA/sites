from django.db import models
from django.conf import settings
from django.utils import timezone
from simple_history.models import HistoricalRecords
from core.models import Product, Unit, Party

class Invoice(models.Model):
    SALE='sale'; PURCHASE='purchase'
    TYPES=[(SALE,'فروش'),(PURCHASE,'خرید')]
    code = models.CharField(max_length=32, unique=True)
    type = models.CharField(max_length=16, choices=TYPES)
    party = models.ForeignKey(Party, on_delete=models.PROTECT)
    date = models.DateTimeField(default=timezone.now)
    discount = models.DecimalField(max_digits=18, decimal_places=2, default=0)
    tax = models.DecimalField(max_digits=18, decimal_places=2, default=0)
    total = models.DecimalField(max_digits=18, decimal_places=2, default=0)
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name='invoices')
    is_deleted = models.BooleanField(default=False)
    history = HistoricalRecords()
    def __str__(self): return f"{self.code} ({self.get_type_display()})"
    @property
    def net_amount(self):
        s = sum([i.total for i in self.items.all()])
        return (s - self.discount) + self.tax

class InvoiceItem(models.Model):
    invoice = models.ForeignKey(Invoice, on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey(Product, on_delete=models.PROTECT)
    unit = models.ForeignKey(Unit, on_delete=models.PROTECT)
    quantity = models.DecimalField(max_digits=18, decimal_places=6)
    unit_price = models.DecimalField(max_digits=18, decimal_places=2)
    total = models.DecimalField(max_digits=18, decimal_places=2)

class Payment(models.Model):
    PAYMENT='payment'; RECEIPT='receipt'
    TYPES=[(PAYMENT,'پرداخت'),(RECEIPT,'دریافت')]
    code = models.CharField(max_length=32, unique=True)
    type = models.CharField(max_length=16, choices=TYPES)
    party = models.ForeignKey(Party, on_delete=models.PROTECT)
    amount = models.DecimalField(max_digits=18, decimal_places=2)
    method = models.CharField(max_length=16, choices=[('cash','نقد'),('bank','بانکی'),('cheque','چک')])
    date = models.DateTimeField(default=timezone.now)
    related_invoice = models.ForeignKey(Invoice, on_delete=models.SET_NULL, null=True, blank=True)
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT)
    is_deleted = models.BooleanField(default=False)
    history = HistoricalRecords()

class Cheque(models.Model):
    number = models.CharField(max_length=64, unique=True)
    bank_name = models.CharField(max_length=128)
    due_date = models.DateField()
    amount = models.DecimalField(max_digits=18, decimal_places=2)
    owner_party = models.ForeignKey(Party, on_delete=models.PROTECT)
    status = models.CharField(max_length=16, choices=[
        ('issued','صادر شده'),('received','دریافتی'),('cleared','پاس شده'),('returned','برگشتی')
    ], default='received')
    history = HistoricalRecords()

class JournalEntry(models.Model):
    code = models.CharField(max_length=32, unique=True)
    date = models.DateTimeField(default=timezone.now)
    description = models.CharField(max_length=255, blank=True)
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT)
    history = HistoricalRecords()

class JournalLine(models.Model):
    entry = models.ForeignKey(JournalEntry, on_delete=models.CASCADE, related_name='lines')
    account = models.CharField(max_length=64)
    debit = models.DecimalField(max_digits=18, decimal_places=2, default=0)
    credit = models.DecimalField(max_digits=18, decimal_places=2, default=0)

class UserActionLog(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT)
    action = models.CharField(max_length=32)
    model = models.CharField(max_length=64)
    object_id = models.CharField(max_length=64)
    timestamp = models.DateTimeField(auto_now_add=True)
    meta = models.JSONField(default=dict, blank=True)
