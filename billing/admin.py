from django.contrib import admin
from .models import Invoice, InvoiceItem, Payment, Cheque, JournalEntry, JournalLine, UserActionLog

class InvoiceItemInline(admin.TabularInline):
    model = InvoiceItem
    extra = 1

@admin.register(Invoice)
class InvoiceAdmin(admin.ModelAdmin):
    inlines = [InvoiceItemInline]
    list_display = ('code','type','party','date','total','is_deleted')

admin.site.register(Payment)
admin.site.register(Cheque)
admin.site.register(JournalEntry)
admin.site.register(JournalLine)
admin.site.register(UserActionLog)
