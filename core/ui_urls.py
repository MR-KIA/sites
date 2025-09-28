from django.urls import path
from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from django.db.models import Sum
from billing.models import Invoice, Payment

@login_required
def dashboard(request):
    sales = Invoice.objects.filter(type='sale', is_deleted=False).aggregate(total=Sum('total'))['total'] or 0
    purchases = Invoice.objects.filter(type='purchase', is_deleted=False).aggregate(total=Sum('total'))['total'] or 0
    receipts = Payment.objects.filter(type='receipt', is_deleted=False).aggregate(total=Sum('amount'))['total'] or 0
    payments = Payment.objects.filter(type='payment', is_deleted=False).aggregate(total=Sum('amount'))['total'] or 0
    ctx = dict(title="Gösterge Paneli", sales_month=sales, purchase_month=purchases, receipts_month=receipts, payments_month=payments, labels=['فروردین','اردیبهشت','خرداد'], data=[sales, purchases, receipts])
    return render(request, 'dashboard.html', ctx)

urlpatterns = [ path('', dashboard, name='dashboard') ]
