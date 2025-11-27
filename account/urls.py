from django.urls import path, include
from . import templateviews

urlpatterns = [
    path('register/', templateviews.register_view, name='register'),
    path('login/', templateviews.login_view, name='login'),
    path('profile/', templateviews.login_view, name='profile'),
    path('logout/', templateviews.login_view, name='logout'),
    path('view-tenants/', templateviews.login_view, name='view_tenants'),
    
    path("tenants/", templateviews.tenant_list, name="tenant_list"),
    path("tenants/add/", templateviews.create_tenant, name="add_tenant"),
    path("tenants/edit/<int:pk>/", templateviews.edit_tenant, name="edit_tenant"),
    path('tenants/delete/<int:pk>/', templateviews.delete_tenant, name='delete_tenant'),
    path(
        "tenants/delete/docs/image/<int:doc_id>/",
        templateviews.delete_tenant_document,
        name="delete_tenant_docs_images"
    ),
    path("tenants/add/family/<int:tenant_id>/", templateviews.add_family_member, name="add_family_member"),
    path("tenants/list/family/<int:tenant_id>/", templateviews.list_family_member, name="family_list"),
    path("tenants/edit/family/<int:pk>/", templateviews.edit_family_member, name="edit_family_member"),
    
    

]