from django.db.models import Sum, Count
from billing.models import Invoice, Payment, InvoiceItem, UserActionLog

def invoice_summary(date_from, date_to, type=None, party_id=None):
    qs = Invoice.objects.filter(date__range=[date_from, date_to], is_deleted=False)
    if type: qs = qs.filter(type=type)
    if party_id: qs = qs.filter(party_id=party_id)
    return qs.aggregate(count=Count('id'), subtotal=Sum('total'), tax=Sum('tax'), discount=Sum('discount'))

def payments_ledger(date_from, date_to, party_id=None, t=None):
    qs = Payment.objects.filter(date__range=[date_from, date_to], is_deleted=False)
    if party_id: qs = qs.filter(party_id=party_id)
    if t: qs = qs.filter(type=t)
    return list(qs.order_by('-date').values('code','date','party__name','amount','method','type'))

def sale_purchase_history(product_id=None, party_id=None, date_from=None, date_to=None):
    qs = InvoiceItem.objects.select_related('invoice','product','invoice__party')
    if product_id: qs = qs.filter(product_id=product_id)
    if party_id: qs = qs.filter(invoice__party_id=party_id)
    if date_from and date_to: qs = qs.filter(invoice__date__range=[date_from, date_to])
    return list(qs.order_by('-invoice__date').values('invoice__code','invoice__type','invoice__date','product__name','quantity','unit__name','total','invoice__party__name'))

def user_activity(date_from, date_to, user_id=None, model=None):
    qs = UserActionLog.objects.filter(timestamp__range=[date_from, date_to])
    if user_id: qs = qs.filter(user_id=user_id)
    if model: qs = qs.filter(model=model)
    return list(qs.order_by('-timestamp').values('user__username','action','model','object_id','timestamp','meta'))
