from django.urls import path, include
from . import templateviews

urlpatterns = [
    path('rent-collection/', templateviews.home_view, name='rent_collection'),
    path('maintenance-requests/', templateviews.home_view, name='maintenance_requests'),
    
    # Room Rent paid 
    path('add-room-rent', templateviews.create_rent_payment, name='add_property_rent'),
    path('edit-room-rent/<int:pk>/', templateviews.edit_rent_payment, name='edit_property_rent'),
    path('room-rent-list', templateviews.rent_payment_list, name='property_rent_list'),
    
    path('pay-due-payment/<int:pk>/', templateviews.due_pay_property_rent, name='due_pay_property_rent'),
    
    path("meter-readings/", templateviews.meter_reading_list, name="meter_reading_list"),
    path("meter-readings/add/", templateviews.create_meter_reading, name="meter_reading_create"),
    path("meter-readings/edit/<int:pk>/", templateviews.edit_meter_reading, name="meter_reading_edit"),
    
    path("maintenance-types/", templateviews.maintenance_type_list, name="maintenance_type_list"),
    path("maintenance-types/add/", templateviews.create_maintenance_type, name="maintenance_type_create"),
    path("maintenance-types/<int:pk>/edit/", templateviews.edit_maintenance_type, name="maintenance_type_edit"),

    path("maintenance/", templateviews.maintenance_list, name="maintenance_list"),
    path("maintenance/add/", templateviews.create_maintenance, name="maintenance_create"),
    path("maintenance/<int:pk>/edit/", templateviews.edit_maintenance, name="maintenance_edit"),
    
    # Tenant url started from here
    path("tenant-rent-list/", templateviews.tenant_rent_list, name="tenant_rent_list"),
    path("tenant-rent-detail/<int:pk>/", templateviews.tenant_rent_detail, name="tenant_rent_detail"),
    
    
]   