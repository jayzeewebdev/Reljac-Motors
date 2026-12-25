from django import forms
from services.models import Service, Vehicle, VehicleOwner

class VehicleForm(forms.ModelForm):
  class Meta:
    model = Vehicle
    fields = ('vin_number', 'vehicle_reg', 'make', 'model',)

class ServiceForm(forms.ModelForm):
  class Meta:
    model = Service
    fields = ('mileage', 'service_type', 'booking_date', 'status',)