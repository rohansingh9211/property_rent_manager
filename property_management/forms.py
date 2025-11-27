from django import forms
from .models import MaintenancdType, Maintenance, MeterReading, PropertyRentInstallment, PropertyRentPaid

class PropertyRentPaidForm(forms.ModelForm):
    class Meta:
        model = PropertyRentPaid
        fields = [
            "tenant", "property", "property_rent_record",
            "month", "year",
            "total_rent", "paid_amount", "remaining_amount",
            "paid_to", "is_fully_paid", "rent_status"
        ]
        
        widgets = {
            "tenant": forms.Select(attrs={"class": "form-control"}),
            "property": forms.Select(attrs={"class": "form-control"}),
            "property_rent_record": forms.Select(attrs={"class": "form-control"}),

            "month": forms.NumberInput(attrs={"class": "form-control", "min": 1, "max": 12}),
            "year": forms.NumberInput(attrs={"class": "form-control"}),

            "total_rent": forms.NumberInput(attrs={"class": "form-control"}),
            "paid_amount": forms.NumberInput(attrs={"class": "form-control"}),
            "remaining_amount": forms.NumberInput(attrs={"class": "form-control"}),

            "paid_to": forms.Select(attrs={"class": "form-control"}),

            "rent_status": forms.Select(attrs={"class": "form-control"}),
            "is_fully_paid": forms.CheckboxInput(attrs={"class": "form-check-input"}),
        }
        
        def __init__(self, *args, **kwargs):
            super().__init__(*args, **kwargs)
            from django.contrib.auth import get_user_model
            User = get_user_model()
            self.fields['tenant'].queryset = User.objects.filter(role='tenant')
            
            # Get all properties
            from .models import Property
            self.fields['property'].queryset = Property.objects.all()
            self.fields['tenant'].empty_label = "Select Tenant"
            self.fields['property'].empty_label = "Select Property"
            self.fields['property_rent_record'].empty_label = "Select Rent Record"
            self.fields['total_rent'].required = False
            self.fields['paid_amount'].required = False
            self.fields['remaining_amount'].required = False
            self.fields['paid_amount'].disabled = False
            self.fields['remaining_amount'].disabled = False
        
        def clean(self):
            cleaned_data = super().clean()
            rent_record = cleaned_data.get("property_rent_record")
            paid_amount = cleaned_data.get("paid_amount")

            if rent_record:
                cleaned_data["total_rent"] = rent_record.amount

            if rent_record and paid_amount is not None:
                cleaned_data["remaining_amount"] = rent_record.amount - paid_amount

            return cleaned_data

class PropertyRentInstallmentForm(forms.ModelForm):
    class Meta:
        model = PropertyRentInstallment
        fields = [
            'amount_pay', 
            'payment_type'
        ]
        
        widgets = {
            "amount_pay": forms.NumberInput(attrs={"class": "form-control"}),
            "payment_type": forms.Select(attrs={"class": "form-control"}),
        }
        
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        from .models import PaymentType
        self.fields['payment_type'].queryset = PaymentType.objects.all()
        self.fields['payment_type'].empty_label = "Select Payment Type"
    


class MeterReadingForm(forms.ModelForm):
    class Meta:
        model = MeterReading
        fields = [
            "tenant",
            "property",
            "month",
            "year",
            "current_unit",
            "previous_unit",
            "rate_per_unit",
            "payment_type",
            "paid_amount",
            "pending_amount",
            "is_fully_paid"
        ]

        widgets = {
            "tenant": forms.Select(attrs={"class": "form-select"}),
            "property": forms.Select(attrs={"class": "form-select"}),

            "month": forms.NumberInput(attrs={"class": "form-control", "min": 1, "max": 12}),
            "year": forms.NumberInput(attrs={"class": "form-control"}),

            "current_unit": forms.NumberInput(attrs={"class": "form-control"}),
            "previous_unit": forms.NumberInput(attrs={"class": "form-control"}),

            "rate_per_unit": forms.NumberInput(attrs={"class": "form-control"}),

            "payment_type": forms.Select(attrs={"class": "form-select"}),
            "paid_amount": forms.NumberInput(attrs={"class": "form-control"}),
            "pending_amount": forms.NumberInput(attrs={"class": "form-control"}),
            "is_fully_paid": forms.CheckboxInput(attrs={"class": "form-check-input"}),
        }


class MaintenanceTypeForm(forms.ModelForm):
    class Meta:
        model = MaintenancdType
        fields = ['property', 'type', 'amount', 'is_active']
    

class MaintenanceForm(forms.ModelForm):
    class Meta:
        model = Maintenance
        fields = [
            'maintenance_type',
            'description',
            'month',
            'year',
            'total_amount',
            'paid_amount',
            'pending_amount',
            'is_fully_paid',
        ]

        widgets = {
            "maintenance_type": forms.Select(attrs={"class": "form-select"}),
            'description': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter property name'}),
            "month": forms.NumberInput(attrs={"class": "form-control"}),
            "year": forms.NumberInput(attrs={"class": "form-control"}),
            "total_amount": forms.NumberInput(attrs={"class": "form-control"}),
            "paid_amount": forms.NumberInput(attrs={"class": "form-control"}),
            "pending_amount": forms.NumberInput(attrs={"class": "form-control"}),
            "is_fully_paid": forms.CheckboxInput(attrs={"class": "form-check-input"}),
        }