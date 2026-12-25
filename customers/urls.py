from django.urls import path
from customers import views

urlpatterns = [
  path('add_customer/', views.add_customer, name='add_customer'),
  path('all_customers/', views.all_customers, name='all_customers'),
  path('edit_customer/<int:customer_id>/', views.edit_customer, name='edit_customer'),
  path('delete_customer/<int:customer_id>/', views.delete_customer, name='delete_customer'),
  
]