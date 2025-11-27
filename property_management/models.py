from django.db import models

from account.models import User
from property.models import Property, PropertyRent

# Create your models here.

RENT_STATUS = (
    ('fullfield', 'Fulfilled'),
    ('unfullfield', 'Unfulfilled'),
)

class PaymentType(models.Model):
    name = models.CharField(max_length=50, null=False, blank=False)
    
    def __str__(self):
        return f"{self.name}"

class PropertyRentPaid(models.Model):
    tenant = models.ForeignKey(
        User, on_delete=models.CASCADE,
        related_name="rent_months",
        limit_choices_to={"role": "tenant"}
    )
    property = models.ForeignKey(Property, on_delete=models.CASCADE, null=False, blank=False)
    property_rent_record = models.ForeignKey(
        PropertyRent,
        on_delete=models.PROTECT,
        null=True,
        blank=True
    )
    month = models.PositiveIntegerField()
    year = models.PositiveIntegerField()
    total_rent = models.DecimalField(max_digits=10, decimal_places=2)
    paid_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    remaining_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    paid_to = models.ForeignKey(
        User, on_delete=models.CASCADE,
        related_name="paid_to",
        limit_choices_to={"role": "owner"}
    )
    is_fully_paid = models.BooleanField(default=False)
    rent_status = models.CharField(
        max_length=20,
        choices=RENT_STATUS,
        default="unfullfield"
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ("tenant", "property", "month", "year")

    def __str__(self):
        return f"{self.tenant.username} - {self.month}/{self.year}"


class PropertyRentInstallment(models.Model):
    property_rent = models.ForeignKey(PropertyRentPaid, related_name='property_rent_installment', on_delete=models.CASCADE)
    amount_pay = models.DecimalField(max_digits=10, decimal_places=2)
    payment_type = models.ForeignKey(
        PaymentType,
        on_delete=models.CASCADE,
        null=False,
        blank=False
    )
    created_at = models.DateTimeField(auto_now_add=True, null=True)
    updated_at = models.DateTimeField(auto_now=True, null=True)

    
    def __str__(self):
        return f"{self.property_rent.property.name} - {self.amount_pay} - {self.payment_type.name}"

class MeterReading(models.Model):
    tenant = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        related_name="electricity_bills",
        limit_choices_to={"role": "tenant"}
    )
    property = models.ForeignKey(Property, on_delete=models.CASCADE)

    month = models.PositiveIntegerField()  
    year = models.PositiveIntegerField()
    
    current_unit = models.PositiveIntegerField()
    previous_unit = models.PositiveIntegerField(blank=True, null=True)

    units_consumed = models.DecimalField(max_digits=10, decimal_places=2)
    rate_per_unit = models.DecimalField(max_digits=10, decimal_places=2)
    total_amount = models.DecimalField(max_digits=10, decimal_places=2)

    paid_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    pending_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0)

    is_fully_paid = models.BooleanField(default=False)
    payment_type = models.ForeignKey(
        PaymentType,
        on_delete=models.CASCADE,
        null=False,
        blank=False
    )
    created_at = models.DateTimeField(auto_now_add=True)
    

    class Meta:
        unique_together = ("tenant", "property", "month", "year")

    def save(self, *args, **kwargs):
        last_reading = (
            MeterReading.objects
            .filter(property=self.property)
            .exclude(pk=self.pk)
            .order_by("-year", "-month")
            .first()
        )
        if last_reading:
            self.previous_unit = last_reading.current_unit
        else:
            self.previous_unit = 0
        self.units_consumed = self.current_unit - self.previous_unit
        self.total_amount = self.units_consumed * float(self.rate_per_unit)
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.property.name} - {self.month}/{self.year}"

class MaintenancdType(models.Model):
    property = models.ForeignKey(Property, on_delete=models.CASCADE)
    type = models.CharField(max_length=50, null=False, blank=False)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    is_active = models.BooleanField(default=True)
    
    def __str__(self):
        return f"{self.property.name} - {self.type}"
    
    
class Maintenance(models.Model):
    maintenance_type = models.ForeignKey(
        MaintenancdType,
        on_delete=models.CASCADE,
        related_name="maintance_type",
        null=False
    )
    description = models.TextField(blank=True, null=True)

    month = models.PositiveIntegerField()
    year = models.PositiveIntegerField()

    total_amount = models.DecimalField(max_digits=10, decimal_places=2)
    paid_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    pending_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0)

    is_fully_paid = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.get_maintenance_type_display()} - {self.month}/{self.year}"
