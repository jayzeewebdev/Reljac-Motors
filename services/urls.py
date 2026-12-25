from django.urls import path
from services import views

urlpatterns = [
  path('add_vehicle/<int:customer_id>/', views.add_vehicle, name='add_vehicle'),
  path('create_service/<int:vehicle_id>/', views.create_service, name='create_service'),
  path('all_services/', views.all_services, name='all_services'),
  path('edit_vehicle/<int:vehicle_id>/', views.edit_vehicle, name='edit_vehicle'),
  path('edit_service/<int:service_id>/', views.edit_service, name='edit_service'),
  path('customer_details/<int:customer_id>/', views.customer_details, name='customer_details'),
]