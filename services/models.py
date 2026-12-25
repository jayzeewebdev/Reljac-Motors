from django.db import models

# Create your models here.
from django.db import models
from decimal import Decimal
from customers.models import VehicleOwner

# Create your models here.

class Vehicle(models.Model):
  owner               = models.ForeignKey(VehicleOwner, on_delete=models.CASCADE)
  vin_number          = models.CharField(max_length=50)
  vehicle_reg         = models.CharField(max_length=20, null=True, blank=True)
  make                = models.CharField(max_length=50)
  model               = models.CharField(max_length=50)
  created_at          = models.DateTimeField(auto_now_add=True)
  updated_at          = models.DateTimeField(auto_now=True)

  def __str__(self):
    return f"{self.owner} {self.make} {self.vin_number}"

class Service(models.Model):

  SERVICE_CHOICES = [
    ('MAJOR SERVICE', 'Major'),
    ('MINOR SERVICE', 'Minor')
  ]

  STATUS_CHOICES = [
    ('BOOKED', 'Booked'),
    ('IN PROGRESS', 'In Progress'),
    ('COMPLETE', 'Complete')
  ]

  vehicle = models.ForeignKey(
    Vehicle,
    on_delete=models.PROTECT,
    related_name='services',
 )
  mileage             = models.PositiveIntegerField()
  service_type        = models.CharField(max_length=50, choices=SERVICE_CHOICES, blank=True)
  booking_date        = models.DateField()
  status              = models.CharField(max_length=20, choices=STATUS_CHOICES, default='BOOKED')
  price               = models.DecimalField(max_digits=20, decimal_places=2, blank=True, null=True)
  created_at          = models.DateTimeField(auto_now_add=True)
  updated_at          = models.DateTimeField(auto_now=True)

  def __str__(self):
    return f"{self.vehicle} {self.service_type}"