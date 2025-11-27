from django import forms
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import AddressForm, PropertyForm, PropertyImageForm, PropertyRentForm
from .models import Address, Property, PropertyImage, PropertyRent, PropertyType
from django.forms import modelformset_factory


def property_view(request):
    return render(request, "property/create_property.html")

@login_required
def add_property(request):
    if request.user.role != 'owner':
        messages.error(request, 'Only property owners can create properties.')
        return redirect('property_list')
    
    if request.method == 'POST':
        property_form = PropertyForm(request.POST)
        rent_form = PropertyRentForm(request.POST)
        image_form = PropertyImageForm(request.POST or None, request.FILES or None)
        
        if property_form.is_valid() and rent_form.is_valid():
            # Save property
            property_instance = property_form.save(commit=False)
            property_instance.owner = request.user
            property_instance.save()
            
            # Save rent information
            rent_instance = rent_form.save(commit=False)
            rent_instance.property = property_instance
            rent_instance.save()
            
            # Save images
            images = request.FILES.getlist('images')
            for image in images:
                PropertyImage.objects.create(property=property_instance, image=image)
            
            messages.success(request, 'Property created successfully!')
            # return redirect('property_detail', property_id=property_instance.id)
            return redirect('add_property')
            
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        property_form = PropertyForm()
        rent_form = PropertyRentForm()
        image_form = PropertyImageForm()
    
    property_types = PropertyType.objects.all()
    
    context = {
        'property_form': property_form,
        'rent_form': rent_form,
        'image_form': image_form,
        'property_types': property_types,
    }
    
    return render(request, 'property/create_property.html', context)

@login_required
def detail_property(request, pk):
    pass

@login_required
def property_list(request):
    properties = Property.objects.filter(owner=request.user)
    return render(request, "property/list_property.html", {"properties": properties})

@login_required
def edit_property(request, pk):
    property = get_object_or_404(Property, pk=pk, owner=request.user)

    rent_instance = PropertyRent.objects.filter(property=property).last()
    images = PropertyImage.objects.filter(property=property)

    if request.method == "POST":
        property_form = PropertyForm(request.POST, instance=property)
        rent_form = PropertyRentForm(request.POST, instance=rent_instance)
        image_form = PropertyImageForm(request.POST, request.FILES)

        if property_form.is_valid() and rent_form.is_valid():
            
            property_form.save()
            rent_form.save()

            # Save new images
            for img in request.FILES.getlist("images"):
                PropertyImage.objects.create(property=property, image=img)

            messages.success(request, "Property updated successfully!")
            return redirect("property_list")

        else:
            messages.error(request, "Please correct the errors below.")

    else:
        property_form = PropertyForm(instance=property)
        rent_form = PropertyRentForm(instance=rent_instance)
        image_form = PropertyImageForm()

    return render(request, "property/edit_property.html", {
        "property": property,
        "property_form": property_form,
        "rent_form": rent_form,
        "image_form": image_form,
        "images": images
    })


@login_required
def delete_property(request, pk):
    property = Property.objects.filter(id=pk).delete()
    return redirect('property_list')
    

@login_required
def delete_property_image(request, image_id):
    image = get_object_or_404(PropertyImage, id=image_id)
    
    if image.property.owner != request.user:
        messages.error(request, "Unauthorized")
        return redirect("property_list")

    image.delete()
    messages.success(request, "Image deleted successfully!")
    return redirect("edit_property", pk=image.property.id)

@login_required
def property_detail(request, pk):
    property = get_object_or_404(Property, id=pk, owner=request.user)
    rent = PropertyRent.objects.filter(property=property).last()
    images = PropertyImage.objects.filter(property=property)

    return render(request, "property/property_detail.html", {
        "property": property,
        "rent": rent,
        "images": images
    })


@login_required
def list_address(request):
    addresses = Address.objects.filter(user=request.user)
    return render(request, "address/list_address.html", {"addresses": addresses})

@login_required
def add_address(request):
    if request.method == "POST":
        form = AddressForm(request.POST, request.FILES)
        if form.is_valid():
            address = form.save(commit=False)
            address.user = request.user
            address.save()
            messages.success(request, "Address added successfully!")
            return redirect("address_list")
        else:
            messages.warning(request, "Please correct the errors below.")
    else:
        form = AddressForm()

    return render(request, "address/create_address.html", {"form": form})

@login_required
def edit_address(request, pk):
    address = get_object_or_404(Address, pk=pk, user=request.user)

    if request.method == "POST":
        form = AddressForm(request.POST, instance=address)
        if form.is_valid():
            form.save()
            messages.success(request, "Address updated successfully!")
            return redirect("address_list")
    else:
        form = AddressForm(instance=address)

    return render(request, "address/edit_address.html", {"form": form})

@login_required
def delete_address(request, pk):
    address = get_object_or_404(Address, pk=pk, user=request.user)

    if request.method == "POST":
        address.delete()
        messages.success(request, "Address deleted successfully.")
        return redirect("address_list")

    return render(request, "address/delete_confirm.html", {"address": address})
