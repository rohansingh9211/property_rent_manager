from django.contrib import admin

from property_management.models import MaintenancdType, Maintenance, PaymentType, PropertyRentInstallment, PropertyRentPaid

# Register your models here.
admin.site.register(PropertyRentPaid)
admin.site.register(PropertyRentInstallment)
admin.site.register(PaymentType)
admin.site.register(MaintenancdType)
admin.site.register(Maintenance)