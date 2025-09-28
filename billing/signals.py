from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver
from core.models import InventoryTransaction
from .models import Invoice, InvoiceItem, Payment, UserActionLog

@receiver(post_save, sender=Invoice)
def log_invoice_save(sender, instance, created, **kwargs):
    UserActionLog.objects.create(
        user=instance.created_by, action='create' if created else 'update',
        model='Invoice', object_id=str(instance.pk), meta={'type': instance.type}
    )

@receiver(post_delete, sender=Invoice)
def log_invoice_delete(sender, instance, **kwargs):
    UserActionLog.objects.create(
        user=instance.created_by, action='delete', model='Invoice', object_id=str(instance.pk)
    )

@receiver(post_save, sender=InvoiceItem)
def create_inventory_movements(sender, instance, created, **kwargs):
    if created:
        InventoryTransaction.objects.create(
            product=instance.product, unit=instance.unit, quantity=instance.quantity,
            type=('out' if instance.invoice.type==Invoice.SALE else 'in'),
            doc_type=f"{instance.invoice.type}_invoice", doc_id=str(instance.invoice.pk),
        )
