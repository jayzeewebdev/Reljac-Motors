from django.contrib import admin

from services.models import Service, Vehicle

# Register your models here.
admin.site.register(Vehicle)
admin.site.register(Service)