from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import Address, ProfileAccount

# Register your models here.
class CustomUserAdmin(UserAdmin):
  model                 = ProfileAccount
  list_display          = ('first_name', 'last_name', 'email', 'role', 'is_staff', 'is_superuser',)
  list_display_links    = ('first_name', 'email',)
  search_fields         = ('email',)

  fieldsets = UserAdmin.fieldsets + (
    (None, 
     {"fields": ['contact_details', 'national_id', 'profile_pic', 'role',]}
     ),
  )

  add_fieldsets = UserAdmin.add_fieldsets + (
    (None, {"fields": ['contact_details', 'national_id', 'profile_pic', 'role',]}),
  )

admin.site.register(ProfileAccount, CustomUserAdmin)
admin.site.register(Address)