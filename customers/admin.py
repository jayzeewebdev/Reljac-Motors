from django.contrib import admin

from customers.models import OwnerAddress, VehicleOwner

class VehicleOwnerAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'last_name', 'national_id', 'contact_details', 'email')
    search_fields = ('email',)

# Register your models here.
admin.site.register(VehicleOwner, VehicleOwnerAdmin)
admin.site.register(OwnerAddress)