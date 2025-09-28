from django.contrib import admin
from .models import User, Unit, Product, Party, InventoryTransaction

admin.site.register(Unit)
admin.site.register(Product)
admin.site.register(Party)
admin.site.register(InventoryTransaction)
admin.site.register(User)
