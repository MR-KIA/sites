from rest_framework import serializers
from .models import Invoice, InvoiceItem, Payment, Cheque

class InvoiceItemSerializer(serializers.ModelSerializer):
    class Meta: model = InvoiceItem; fields = '__all__'

class InvoiceSerializer(serializers.ModelSerializer):
    items = InvoiceItemSerializer(many=True, required=False)
    class Meta: model = Invoice; fields = ['id','code','type','party','date','discount','tax','total','items']
    def create(self, validated):
        items = validated.pop('items', [])
        inv = Invoice.objects.create(**validated)
        for it in items:
            InvoiceItem.objects.create(invoice=inv, **it)
        inv.total = inv.net_amount; inv.save(update_fields=['total'])
        return inv

class PaymentSerializer(serializers.ModelSerializer):
    class Meta: model = Payment; fields = '__all__'

class ChequeSerializer(serializers.ModelSerializer):
    class Meta: model = Cheque; fields = '__all__'
