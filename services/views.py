from django.shortcuts import get_object_or_404, redirect, render
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_http_methods
from customers.models import VehicleOwner
from services.forms import ServiceForm, VehicleForm
from services.models import Service, Vehicle

# Create your views here.
def add_vehicle(request, customer_id):
  customer = get_object_or_404(VehicleOwner, pk=customer_id)

  if request.method == 'POST':
    vehicle_form = VehicleForm(request.POST)
    if vehicle_form.is_valid():
      vehicle = vehicle_form.save(commit=False)
      vehicle.owner = customer
      vehicle.save()
      return redirect('create_service', vehicle_id=vehicle.pk)

  else:
    vehicle_form = VehicleForm()

  context = {
    'vehicle_form': vehicle_form,
  }
  return render(request, 'services/add_vehicle.html', context)

def create_service(request, vehicle_id):
  vehicle = get_object_or_404(Vehicle, pk=vehicle_id)

  if request.method == 'POST':
    service_form = ServiceForm(request.POST)
    if service_form.is_valid():
      service = service_form.save(commit=False)
      service.vehicle = vehicle
      service.save()
      return redirect('all_services')

  else:
    service_form = ServiceForm()

  context = {
    'service_form': service_form,
  }
  return render(request, 'services/create_service.html', context)

def edit_vehicle(request, vehicle_id):
  vehicle = get_object_or_404(Vehicle, pk=vehicle_id)

  if request.method == 'POST':
    form = VehicleForm(request.POST, instance=vehicle)
    if form.is_valid():
      form.save()
      return redirect('edit_service', service_id=vehicle.pk)

  else:
    form = VehicleForm(instance=vehicle)

  context = {
    'form': form,
  }
  return render(request, 'services/edit_vehicle.html', context)

def edit_service(request, service_id):
  service = get_object_or_404(Service, pk=service_id)

  if request.method == 'POST':
    form = ServiceForm(request.POST, instance=service)
    if form.is_valid():
      form.save()
      return redirect('all_services')

  else:
    form = ServiceForm(instance=service)

  context = {
    'form': form,
  }
  return render(request, 'services/edit_service.html', context)

def customer_details(request, customer_id):
    customer = get_object_or_404(VehicleOwner, pk=customer_id)

    vehicles = customer.vehicle_set.prefetch_related('services')

    context = {
        'customer': customer,
        'vehicles': vehicles,
    }

    return render(request, 'services/customer_details.html', context)

def all_services(request):
  services = Service.objects.all()

  context = {
    'services': services,
  }
  return render(request, 'services/all_services.html', context)