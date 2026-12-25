from django import forms

from customers.models import OwnerAddress, VehicleOwner

class VehicleOwnerForm(forms.ModelForm):
  class Meta:
    model = VehicleOwner
    fields = '__all__'

class OwnerAddressForm(forms.ModelForm):
  class Meta:
    model = OwnerAddress
    fields = ('street_name', 'section', 'area', 'area_code',)