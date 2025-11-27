import json
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required

from account.models import User
from property.models import Property, PropertyRent
from property_management.forms import MaintenanceForm, MaintenanceTypeForm, MeterReadingForm, PropertyRentInstallmentForm, PropertyRentPaidForm
from django.contrib import messages

from property_management.models import MaintenancdType, Maintenance, MeterReading, PropertyRentPaid


def home_view(request):
    """Render login template and handle login"""
    return render(request, 'accounts/login.html')


@login_required
def create_rent_payment(request):
    if request.method == "POST":
        form = PropertyRentPaidForm(request.POST)
        if form.is_valid():
            payment = form.save(commit=False)
            payment.remaining_amount = payment.total_rent - payment.paid_amount
            payment.is_fully_paid = payment.remaining_amount == 0
            payment.save()
            messages.success(request, "Rent payment record added successfully.")
            return redirect("property_rent_list")
    else:
        form = PropertyRentPaidForm()
    rent_records = list(PropertyRent.objects.values("id", "amount"))
    for r in rent_records:
        r["amount"] = float(r["amount"])
    return render(request, "property_rent/create_property_rent.html", {
        "form": form,
        "rent_records": json.dumps(rent_records),
    })

@login_required
def edit_rent_payment(request, pk):
    try:
        property_rent_paid = PropertyRentPaid.objects.select_related(
            'tenant', 'property', 'property_rent_record', 'paid_to'
        ).get(id=pk)
    except PropertyRentPaid.DoesNotExist:
        messages.error(request, "Rent payment record not found.")
        return redirect('property_rent_list')
    
    if request.method == 'POST':
        form = PropertyRentPaidForm(request.POST, instance=property_rent_paid)
        if form.is_valid():
            form.save()
            messages.success(request, "Rent payment updated successfully!")
            return redirect('property_rent_list')
        else:
            messages.error(request, "Please correct the errors below.")
    else:
        form = PropertyRentPaidForm(instance=property_rent_paid)
    
    rent_records = list(PropertyRent.objects.values("id", "amount"))
    for r in rent_records:
        r["amount"] = float(r["amount"])
    context = {
        'form': form,
        'property_rent_paid': property_rent_paid,
        "rent_records": json.dumps(rent_records),
        'title': 'Edit Rent Payment'
    }
    return render(request, 'property_rent/edit_property_rent.html', context)
        


@login_required
def rent_payment_list(request):
    qs = PropertyRentPaid.objects.select_related(
        "tenant", "property"
    ).order_by("-created_at")

    # Apply Filters
    property_id = request.GET.get("property")
    tenant_id = request.GET.get("tenant")
    status = request.GET.get("status")
    month = request.GET.get("month")
    year = request.GET.get("year")
    created_from = request.GET.get("created_from")
    created_to = request.GET.get("created_to")

    if property_id:
        qs = qs.filter(property_id=property_id)

    if tenant_id:
        qs = qs.filter(tenant_id=tenant_id)

    if status:
        qs = qs.filter(rent_status=status)

    if month:
        qs = qs.filter(month=month)

    if year:
        qs = qs.filter(year=year)

    if created_from:
        qs = qs.filter(created_at__date__gte=created_from)

    if created_to:
        qs = qs.filter(created_at__date__lte=created_to)

    properties = Property.objects.all()
    tenants = User.objects.filter(role="tenant")
    
    return render(request, "property_rent/list_property_rent.html", {
        "payments": qs,
        "properties": properties,
        "tenants": tenants,
        "selected_property": property_id,
        "selected_tenant": tenant_id
    })


@login_required
def due_pay_property_rent(request, pk):
    try:
        property_rent_paid = (
            PropertyRentPaid.objects
            .select_related('tenant', 'property', 'property_rent_record', 'paid_to')
            .prefetch_related('property_rent_installment')
            .get(id=pk)
        )
    except PropertyRentPaid.DoesNotExist:
        messages.error(request, "Rent payment record not found.")
        return redirect("property_rent_list")

    if request.method == "POST":
        installment_form = PropertyRentInstallmentForm(request.POST)

        if installment_form.is_valid():
            amount = installment_form.cleaned_data["amount_pay"]

            if amount <= 0:
                messages.error(request, "Amount must be greater than zero.")
                return redirect(request.path)

            if property_rent_paid.is_fully_paid:
                messages.warning(request, "This rent is already fully paid.")
                return redirect("property_rent_list")

            if amount > property_rent_paid.remaining_amount:
                messages.error(request, "Installment amount cannot exceed remaining balance.")
                return redirect(request.path)

            property_rent_paid.paid_amount += amount
            property_rent_paid.remaining_amount = property_rent_paid.total_rent - property_rent_paid.paid_amount

            if property_rent_paid.remaining_amount <= 0:
                property_rent_paid.is_fully_paid = True
                property_rent_paid.rent_status = "fullfield"
            property_rent_paid.save()

            installment = installment_form.save(commit=False)
            installment.property_rent = property_rent_paid
            installment.save()

            messages.success(request, "Installment added successfully!")
            return redirect("property_rent_list")

        else:
            messages.error(request, "Please correct the errors below.")

    else:
        form = PropertyRentPaidForm(instance=property_rent_paid)
        installment_form = PropertyRentInstallmentForm()

    context = {
        "form": form,
        "property_rent_paid": property_rent_paid,
        "property_rent_installment": installment_form,
        "title": "Pay Due Rent",
    }

    return render(request, "property_rent/due_pay_property_rent.html", context)

@login_required
def create_meter_reading(request):
    if request.method == "POST":
        form = MeterReadingForm(request.POST)
        if form.is_valid():
            if form.cleaned_data['property'].property_electricity_allowed == False:
                messages.warning(request, "Meter Reading not allowed on this property")
                return render(request, "meter_reading/add_edit_meter_reading.html", {"form": form, "title": "Edit Meter Reading"})
            instance = form.save(commit=False)
            prev = instance.previous_unit or 0
            instance.units_consumed = instance.current_unit - prev
            instance.total_amount = instance.units_consumed * instance.rate_per_unit
            instance.pending_amount = instance.total_amount - instance.paid_amount
            instance.is_fully_paid = instance.pending_amount <= 0

            instance.save()
            messages.success(request, "Meter Reading Added Successfully!")
            return redirect("meter_reading_list")
    else:
        form = MeterReadingForm()

    return render(request, "meter_reading/add_edit_meter_reading.html", {"form": form, "title": "Add Meter Reading"})

@login_required
def edit_meter_reading(request, pk):
    meter = get_object_or_404(MeterReading, id=pk)

    if request.method == "POST":
        form = MeterReadingForm(request.POST, instance=meter)
        if form.is_valid():
            instance = form.save(commit=False)
            if form.cleaned_data['property'].property_electricity_allowed == False:
                messages.warning(request, "Meter Reading not allowed on this property")
                return render(request, "meter_reading/add_edit_meter_reading.html", {"form": form, "title": "Edit Meter Reading"})

            prev = instance.previous_unit or 0
            instance.units_consumed = instance.current_unit - prev
            instance.total_amount = instance.units_consumed * instance.rate_per_unit
            instance.pending_amount = instance.total_amount - instance.paid_amount
            instance.is_fully_paid = instance.pending_amount <= 0

            instance.save()
            messages.success(request, "Meter Reading Updated Successfully!")
            return redirect("meter_reading_list")
    else:
        form = MeterReadingForm(instance=meter)

    return render(request, "meter_reading/add_edit_meter_reading.html", {"form": form, "title": "Edit Meter Reading"})

@login_required
def meter_reading_list(request):
    readings = MeterReading.objects.select_related("tenant", "property").order_by("-created_at")
    tenant = request.GET.get("tenant")
    property_id = request.GET.get("property")
    month = request.GET.get("month")
    year = request.GET.get("year")
    status = request.GET.get("status")
    created_from = request.GET.get("created_from")
    created_to = request.GET.get("created_to")

    # Filters
    if tenant:
        readings = readings.filter(tenant_id=tenant)

    if property_id:
        readings = readings.filter(property_id=property_id)

    if month:
        readings = readings.filter(month=month)

    if year:
        readings = readings.filter(year=year)

    if status == "paid":
        readings = readings.filter(is_fully_paid=True)
    elif status == "pending":
        readings = readings.filter(is_fully_paid=False)

    if created_from:
        readings = readings.filter(created_at__date__gte=created_from)

    if created_to:
        readings = readings.filter(created_at__date__lte=created_to)

    # Data for dropdowns
    tenants = User.objects.filter(role="tenant")
    properties = Property.objects.all()
    
    
    months = list(range(1, 13))
    years = list(range(2020, 3000))

    return render(request, "meter_reading/list_meter_reading.html", {
        "readings": readings,
        "title": "Meter Reading Records",
        "tenants": tenants,
        "properties": properties,
        "request": request,
        "months": months,
        "years": years,
    })


@login_required
def maintenance_type_list(request):
    types = MaintenancdType.objects.all()
    return render(request, "maintenance/maintenance_type/list_maintenance_type.html", {"types": types})

@login_required
def create_maintenance_type(request):
    if request.method == "POST":
        form = MaintenanceTypeForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("maintenance_type_list")
    else:
        form = MaintenanceTypeForm()
    return render(request, "maintenance/maintenance_type/create_edit_maintenance_type.html", {"form": form})

@login_required
def edit_maintenance_type(request, pk):
    instance = get_object_or_404(MaintenancdType, pk=pk)
    if request.method == "POST":
        form = MaintenanceTypeForm(request.POST, instance=instance)
        if form.is_valid():
            form.save()
            return redirect("maintenance_type_list")
    else:
        form = MaintenanceTypeForm(instance=instance)
    return render(request, "maintenance/maintenance_type/create_edit_maintenance_type.html", {"form": form})


@login_required
def maintenance_list(request):
    items = Maintenance.objects.select_related("maintenance_type").all()
    return render(request, "maintenance/maintenance_list.html", {"items": items})


@login_required
def create_maintenance(request):
    if request.method == "POST":
        form = MaintenanceForm(request.POST)
        if form.is_valid():
            payment = form.save(commit=False)
            payment.pending_amount = payment.total_amount - payment.paid_amount
            payment.is_fully_paid = payment.pending_amount == 0
            payment.save()
            return redirect("maintenance_list")
    else:
        form = MaintenanceForm()
        
    maintenance_type =  list(MaintenancdType.objects.values("id", "type", "amount"))
    for r in maintenance_type:
        r["amount"] = float(r["amount"])
    return render(request, "maintenance/create_edit_maintenance.html", {"form": form, "maintenance_type": json.dumps(maintenance_type)})


@login_required
def edit_maintenance(request, pk):
    instance = get_object_or_404(Maintenance, pk=pk)
    if request.method == "POST":
        form = MaintenanceForm(request.POST, instance=instance)
        if form.is_valid():
            payment = form.save(commit=False)
            payment.pending_amount = payment.total_amount - payment.paid_amount
            payment.is_fully_paid = payment.pending_amount == 0
            payment.save()
            return redirect("maintenance_list")
    else:
        form = MaintenanceForm(instance=instance)
    maintenance_type =  list(MaintenancdType.objects.values("id", "type", "amount"))
    for r in maintenance_type:
        r["amount"] = float(r["amount"])
    return render(request, "maintenance/create_edit_maintenance.html", {"form": form, "maintenance_type": json.dumps(maintenance_type)})



# Tenant view started from here 

@login_required
def tenant_rent_list(request):
    tenant = request.user
    rent_records = PropertyRentPaid.objects.filter(tenant=tenant).select_related("property")

    context = {
        "title": "Rent History",
        "rent_records": rent_records
    }
    return render(request, "tenant_ui_view/tenant_rent_list.html", context)

@login_required
def tenant_rent_detail(request, pk):
    rent = PropertyRentPaid.objects.select_related("property").get(id=pk, tenant=request.user)

    installments = rent.property_rent_installment.all().order_by("-created_at")

    context = {
        "title": "Rent Details",
        "rent": rent,
        "installments": installments
    }
    return render(request, "tenant_ui_view/tenant_rent_view.html", context)

