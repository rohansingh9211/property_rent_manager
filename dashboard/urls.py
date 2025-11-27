from django.urls import path, include
from . import templateviews

urlpatterns = [
    path('home/', templateviews.home_view, name='home'),
    path('dashboard/', templateviews.owner_dashboard_view, name='dashboard'),
    path('tenant-dashboard/', templateviews.tenant_dashboard_view, name='tenant_dashboard')
    

]