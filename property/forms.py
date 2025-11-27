# properties/forms.py
from .models import Address
from django import forms
from .models import Property, PropertyImage, PropertyRent, PropertyType

class PropertyForm(forms.ModelForm):
    class Meta:
        model = Property
        fields = ['address', 'type', 'name', 'description', 'is_active', 'is_occupied', 'property_rent_allowed', 'property_electricity_allowed']
        widgets = {
            'address': forms.Select(attrs={'class': 'form-select', 'id': 'address-select'}),
            'type': forms.Select(attrs={'class': 'form-select'}),
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter property name'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'Enter property description'}),
            'is_active': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'is_occupied': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'property_rent_allowed': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'property_electricity_allowed': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            
            
        }
        labels = {
            'address': 'Property Address',
            'type': 'Property Type',
            'name': 'Property Name',
            'description': 'Description',
            'is_active': 'Active Listing',
            'is_occupied': 'Occupied Listing',
            'property_rent_allowed': 'Property Rent Listing',
            'property_electricity_allowed': 'Property Electricity Listing'
        }
        
    def __init__(self, *args, **kwargs):
        user = kwargs.pop('user', None)
        super().__init__(*args, **kwargs)
        
        if user:
            self.fields['address'].queryset = Address.objects.filter(user=user)
        else:
            self.fields['address'].queryset = Address.objects.all()

# Multiple image upload form (as a regular Form, not ModelForm)
class MultiFileInput(forms.ClearableFileInput):
    allow_multiple_selected = True  

class PropertyImageForm(forms.Form):
    images = forms.FileField(
        widget=MultiFileInput(attrs={
            'class': 'form-control',
            'accept': 'image/*'
        }),
        required=False,
        label='Upload Images'
    )



class PropertyRentForm(forms.ModelForm):
    class Meta:
        model = PropertyRent
        fields = ['amount', 'effective_from', ]
        widgets = {
            'amount': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter monthly rent amount',
                'min': '0',
                'step': '0.01'
            }),
            'effective_from': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),
        }
        labels = {
            'amount': 'Monthly Rent (₹)',
            'effective_from': 'Effective From',
        }


class AddressForm(forms.ModelForm):
    class Meta:
        model = Address
        fields = [
            'address_line_1',
            'address_line_2',
            'city',
            'state',
            'pincode',
            'latitude',
            'longitude'
        ]
        widgets = {
            'address_line_1': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter address line 1'
            }),
            'address_line_2': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter address line 2 (optional)'
            }),
            'city': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter city'
            }),
            'state': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter state'
            }),
            'pincode': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter pincode'
            }),
            'latitude': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Latitude (optional)',
                'step': '0.000001'
            }),
            'longitude': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Longitude (optional)',
                'step': '0.000001'
            }),
            'user': forms.Select(attrs={
                'class': 'form-control'
            })
        }
        labels = {
            'address_line_1': 'Address Line 1',
            'address_line_2': 'Address Line 2',
            'pincode': 'PIN Code',
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Make latitude and longitude not required since they are blank=True, null=True
        self.fields['latitude'].required = False
        self.fields['longitude'].required = False
        self.fields['address_line_2'].required = False