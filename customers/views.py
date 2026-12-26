from django.shortcuts import get_object_or_404, redirect, render
from django.contrib.auth.decorators import login_required
from customers.forms import VehicleOwnerForm
from customers.models import VehicleOwner
from services.models import Vehicle
from django.views.decorators.http import require_http_methods
from django.core.exceptions import PermissionDenied

# Create your views here.

@login_required
@require_http_methods(['GET', 'POST'])
def add_customer(request):
  if not request.user.add_customer():
    raise PermissionDenied('You are not authorized to perform such activities!')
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


@login_required
@require_http_methods(['GET', 'POST'])
def edit_customer(request, customer_id):
  if not request.user.add_customer('You are not authorized to perform such activities!'):
    raise PermissionDenied()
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


@login_required
@require_http_methods(['GET', 'POST'])
def all_customers(request):
  if not request.user.add_customer():
    raise PermissionDenied('You are not authorized to perform such activities!')
  customers = VehicleOwner.objects.all()
  #customer = VehicleOwner.objects.count()

  context = {
    'customers': customers,
    #'customer': customer,
  }
  return render(request, 'customers/all_customers.html', context)