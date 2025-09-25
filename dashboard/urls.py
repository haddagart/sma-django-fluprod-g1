from django.urls import path
from . import views

urlpatterns = [
    path('vendor/', views.vendor_dashboard, name='vendor_dashboard'),
    path('admin/', views.admin_dashboard, name='admin_dashboard'),
]