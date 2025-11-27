from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.db.models import Prefetch
from property.models import Property, PropertyRent
from django.db.models import Sum
from property_management.models import Maintenance, MeterReading, PropertyRentInstallment, PropertyRentPaid

def home_view(request):
    """Render login template and handle login"""
    return render(request, 'accounts/login.html')

@login_required
def owner_dashboard_view(request):
    properties = Property.objects.filter(owner=request.user).select_related(
        'type', 'address'
    ).prefetch_related(
        'images',
        Prefetch('proprty_rent', 
                queryset=PropertyRent.objects.order_by('-id'), 
                to_attr='rent_info')
    ).all()
    total_properties = properties.count()
    occupied_properties = properties.filter(is_occupied=True).count()
    monthly_revenue = sum(
        rental.paid_amount for rental in 
        PropertyRentPaid.objects.filter(property__owner=request.user, is_fully_paid=True)
    )
    # Get pending maintenance requests
    pending_requests = PropertyRentPaid.objects.filter(
        rent_status='fullfield', 
    ).count()
    
    recent_applications = PropertyRentPaid.objects.filter(
        paid_to = request.user
    ).order_by('-updated_at')[:5]
    
    recent_payments = PropertyRentInstallment.objects.filter(
        property_rent__paid_to=request.user
    ).select_related('property_rent').order_by('-updated_at')[:5]
    
    print(recent_payments[0].property_rent.tenant.first_name)
    pending_maintenance = []
    context={
        "total_properties": total_properties,
        'occupied_properties': occupied_properties,
        'monthly_revenue': monthly_revenue,
        'pending_requests': pending_requests,
        'properties': properties[:5],  # Recent 5 properties
        'recent_applications': recent_applications,
        'recent_payments': recent_payments,
        'pending_maintenance': pending_maintenance,
    }
    return render(request, 'dashboard/owner_dashboard.html', context=context)

@login_required
def tenant_dashboard_view(request):
    tenant = request.user
    rent_record = (
        PropertyRentPaid.objects
        .select_related("property", "property__address", "property__type")
        .filter(tenant=tenant)
        .order_by("-created_at")
        .first()
    )

    property_record = rent_record.property if rent_record else None

    latest_meter = (
        MeterReading.objects
        .filter(tenant=tenant)
        .order_by('-created_at')
        .first()
    )

    maintenance_records = (
        Maintenance.objects
        .filter(maintenance_type__property=property_record)
        .select_related("maintenance_type")
        .order_by('-created_at')
    ) if property_record else []

    total_due = sum(m.pending_amount for m in maintenance_records) if maintenance_records else 0

    rent_history = PropertyRentPaid.objects.filter(tenant=tenant)

    total_rent_due = rent_history.aggregate(Sum("remaining_amount")).get("remaining_amount__sum") or 0
    total_paid = rent_history.aggregate(Sum("paid_amount")).get("paid_amount__sum") or 0

    latest_rent = rent_history.order_by("-created_at").first()

    context = {
        "tenant": tenant,
        "property": property_record,
        "latest_meter": latest_meter,
        "maintenance_records": maintenance_records[:5] if maintenance_records else [],
        "total_due": total_due,
        "total_rent_due": total_rent_due,
        "total_paid": total_paid,
        "latest_rent": latest_rent,
        "title": "Tenant Dashboard"
    }

    return render(request, "dashboard/tenant_dashboard.html", context)