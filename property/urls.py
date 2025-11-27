from django.urls import path, include
from . import templateviews

urlpatterns = [
    path('property-list/', templateviews.property_list, name='property_list'),
    path('add-property/', templateviews.add_property, name='add_property'),
    path('edit-property/<int:pk>/', templateviews.edit_property, name='edit_property'),
    path('delete-property/<int:pk>/', templateviews.delete_property, name='delete_property'),
    path('delete-property-image/<int:image_id>/', templateviews.delete_property_image, name='delete_property_image'),
    path('detail-property/<int:pk>/', templateviews.property_detail, name='property_detail'),

    
    path('add-address/', templateviews.add_address, name='add_address'),
    path('list-address/', templateviews.list_address, name='list_address'),
    path('edit-address/<int:pk>/', templateviews.edit_address, name='edit_address'),
    path("delete-address/<int:pk>/", templateviews.delete_address, name="delete_address"),
    path("detail-property/<int:pk>/", templateviews.delete_address, name="property_detail"),
    

]