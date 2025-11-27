from django.db import models

# from account.models import User
from roomrent_manager import settings

# Create your models here.



class PropertyType(models.Model):
    type = models.CharField(max_length=50, null=False, blank=False)
    
    def __str__(self):
        return f"{self.type}"
    
class Address(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="address_own",
        limit_choices_to={"role": "owner"}
    )
    address_line_1 = models.CharField(max_length=255)
    address_line_2 = models.CharField(max_length=255, blank=True, null=True)
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    pincode = models.CharField(max_length=10)
    latitude = models.DecimalField(max_digits=9, decimal_places=6, blank=True, null=True)
    longitude = models.DecimalField(max_digits=9, decimal_places=6, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.address_line_1}, {self.city}"
    

class Property(models.Model):
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="rooms",
        limit_choices_to={"role": "owner"}
    )
    address = models.ForeignKey(
        Address,
        on_delete=models.SET_NULL,
        null=True,
        related_name="properties"
    )
    type = models.ForeignKey(PropertyType, on_delete=models.CASCADE, related_name="property_type")
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True)
    is_occupied = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    property_rent_allowed = models.BooleanField(default=False)
    property_electricity_allowed = models.BooleanField(default=False)

    def __str__(self):
        return self.name
    
    def get_rent_amount(self):
        """Get the current rent amount for this property"""
        try:
            return self.propertyrent.amount
        except PropertyRent.DoesNotExist:
            return 0
    
    def get_main_image(self):
        """Get the first image or None"""
        return self.images.first()
    
    def is_vacant(self):
        """Check if property is vacant"""
        return not self.is_occupied
    
    class Meta:
        verbose_name_plural = "Properties"


class PropertyImage(models.Model):
    property = models.ForeignKey(Property, on_delete=models.CASCADE, related_name="images")
    image = models.ImageField(upload_to="rooms/")
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Image for {self.property.name}"

class PropertyRent(models.Model):
    property = models.ForeignKey(Property, on_delete=models.CASCADE, related_name="proprty_rent")
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    effective_from = models.DateField()
    effective_to = models.DateField(blank=True, null=True)

    def __str__(self):
        return f"{self.property.name} - {self.amount}"
