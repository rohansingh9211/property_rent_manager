from django import forms
from .models import User, FamilyMember, UserVerificationDoc
from django.forms import modelformset_factory, inlineformset_factory

class TenantForm(forms.ModelForm):
    class Meta:
        model = User
        fields = [
            "username",
            "first_name",
            "last_name",
            "email",
            "is_active",
            "phone_number",
            "age",
            "address",
            "from_address",
            "profile",
            "addhar_card_number",
            "gender",
            "family_head",
            "marital_status",
        ]

        widgets = {
            "username": forms.TextInput(attrs={"class": "form-control"}),
            "first_name": forms.TextInput(attrs={"class": "form-control"}),
            "last_name": forms.TextInput(attrs={"class": "form-control"}),
            "email": forms.EmailInput(attrs={"class": "form-control"}),

            "phone_number": forms.TextInput(attrs={"class": "form-control"}),
            "age": forms.NumberInput(attrs={"class": "form-control"}),

            "address": forms.Textarea(attrs={"rows": 2, "class": "form-control"}),
            "from_address": forms.Textarea(attrs={"rows": 2, "class": "form-control"}),

            "addhar_card_number": forms.TextInput(attrs={"class": "form-control"}),

            "gender": forms.Select(attrs={"class": "form-select"}),
            "marital_status": forms.Select(attrs={"class": "form-select"}),

            "profile": forms.FileInput(attrs={"class": "form-control"}),
            "is_active": forms.CheckboxInput(attrs={"class": "form-check-input"}),
            "family_head": forms.CheckboxInput(attrs={"class": "form-check-input"}),
        }



class FamilyMemberForm(forms.ModelForm):
    class Meta:
        model = FamilyMember
        fields = [
            "name",
            "relationship",
            "age",
            "gender",
            "phone_number",
            "profile_photo",
            "id_document",
        ]
        widgets = {
            "name": forms.TextInput(attrs={"class": "form-control"}),
            "relationship": forms.TextInput(attrs={"class": "form-control"}),
            "age": forms.NumberInput(attrs={"class": "form-control"}),
            "gender": forms.Select(attrs={"class": "form-control"}),
            "phone_number": forms.TextInput(attrs={"class": "form-control"}),
            "profile_photo": forms.FileInput(attrs={"class": "form-control"}),
            "id_document": forms.FileInput(attrs={"class": "form-control"}),
        }
    

class TenantCreateForm(forms.ModelForm):
    class Meta:
        model = User
        fields = [
            "username",
            "first_name",
            "last_name",
            "email",
            "is_active",
            "phone_number",
            "age",
            "address",
            "from_address",
            "profile",
            "addhar_card_number",
            "gender",
            "family_head",
            "marital_status",
        ]

        widgets = {
            "username": forms.TextInput(attrs={"class": "form-control"}),
            "first_name": forms.TextInput(attrs={"class": "form-control"}),
            "last_name": forms.TextInput(attrs={"class": "form-control"}),
            "email": forms.EmailInput(attrs={"class": "form-control"}),

            "phone_number": forms.TextInput(attrs={"class": "form-control"}),
            "age": forms.NumberInput(attrs={"class": "form-control"}),

            "address": forms.Textarea(attrs={"rows": 2, "class": "form-control"}),
            "from_address": forms.Textarea(attrs={"rows": 2, "class": "form-control"}),

            "addhar_card_number": forms.TextInput(attrs={"class": "form-control", "pattern": "[0-9]+","inputmode": "numeric"}),

            "gender": forms.Select(attrs={"class": "form-select"}),
            "marital_status": forms.Select(attrs={"class": "form-select"}),

            "profile": forms.FileInput(attrs={"class": "form-control"}),
            "is_active": forms.CheckboxInput(attrs={"class": "form-check-input"}),
            "family_head": forms.CheckboxInput(attrs={"class": "form-check-input"}),
        }

class MultiFileInput(forms.ClearableFileInput):
    allow_multiple_selected = True 
    
class DocumentForm(forms.ModelForm):
    class Meta:
        model = UserVerificationDoc
        fields = ["doc_title"]
        widgets = {
            "doc_title": forms.TextInput(attrs={"class": "form-control"}),
            # "asset": MultiFileInput(attrs={
            #     "class": "form-control",
            #     "accept": "image/*" ,
            #     "multiple": True
            # }),
        }
    # def __init__(self, *args, **kwargs):
    #     super().__init__(*args, **kwargs)
    #     self.fields["asset"].required = False    