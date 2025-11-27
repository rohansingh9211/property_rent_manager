from .models import Address, Property, PropertyImage, PropertyRent, PropertyType
from django.contrib import admin

# Register your models here.
admin.site.register(Address)
admin.site.register(PropertyType)
admin.site.register(Property)
admin.site.register(PropertyImage)
admin.site.register(PropertyRent)