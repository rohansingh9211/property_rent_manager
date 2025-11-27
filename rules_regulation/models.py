from django.db import models

from account.models import User

# Create your models here.
class OwnerRules(models.Model):
    owner = models.ForeignKey(
        User, on_delete=models.CASCADE,
        limit_choices_to={"role": "owner"}
    )

    rule_title = models.CharField(max_length=255)
    description = models.TextField()

    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.rule_title} - {self.owner.username}"

class OwnerCharge(models.Model):
    CHARGE_TYPES = [
        ("room_rent", "Room Rent"),
        ("electricity", "Electricity"),
        ("water", "Water"),
        ("maintenance", "Maintenance"),
        ("wifi", "Wi-Fi/Internet"),
        ("security_deposit", "Security Deposit"),
        ("housekeeping", "Housekeeping"),
        ("cleaning", "Cleaning/Waste Charges"),
        ("food", "Food/Mess"),
        ("extra_bed", "Extra Bed"),
        ("late_fee", "Late Payment Penalty"),
        ("other", "Other"),
    ]

    owner = models.ForeignKey(
        User, on_delete=models.CASCADE,
        limit_choices_to={"role": "owner"}
    )

    charge_type = models.CharField(max_length=50, choices=CHARGE_TYPES)
    amount = models.DecimalField(max_digits=10, decimal_places=2)

    description = models.TextField(blank=True, null=True)

    effective_from = models.DateField()
    effective_to = models.DateField(blank=True, null=True)

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.owner.username} - {self.charge_type} - ₹{self.amount}"
