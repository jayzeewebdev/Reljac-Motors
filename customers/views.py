from django.shortcuts import get_object_or_404, redirect, render

from customers.forms import VehicleOwnerForm
from customers.models import VehicleOwner
from services.models import Vehicle

# Create your views here.
def add_customer(request):
  if request.method == 'POST':
    customer_form = VehicleOwnerForm(request.POST, request.FILES)

    if customer_form.is_valid():
      customer = customer_form.save()
      return redirect('add_vehicle', customer_id=customer.pk)

  else:
    customer_form = VehicleOwnerForm()

  context = {
    'customer_form': customer_form,
  }
  return render(request, 'customers/add_customer.html', context)

def edit_customer(request, customer_id):
  customer = get_object_or_404(VehicleOwner, pk=customer_id)

  if request.method == 'POST':
    form = VehicleOwnerForm(request.POST, request.FILES, instance=customer)
    if form.is_valid():
      form.save()
      return redirect('edit_vehicle', vehicle_id=customer.pk)

  else:
    form = VehicleOwnerForm(instance=customer)

  context = {
    'form': form,
  }
  return render(request, 'customers/edit_customer.html', context)

def delete_customer(request, customer_id):
  pass



def all_customers(request):
  customers = VehicleOwner.objects.all()

  context = {
    'customers': customers,
  }
  return render(request, 'customers/all_customers.html', context)