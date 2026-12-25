from django.db import models

# Create your models here.
class VehicleOwner(models.Model):
  first_name          = models.CharField(max_length=50)
  last_name           = models.CharField(max_length=30)
  national_id         = models.CharField(max_length=13, unique=True)
  contact_details     = models.CharField(max_length=20)
  profile_pic         = models.ImageField(upload_to='images/pictures')
  email               = models.EmailField(unique=True, blank=True, null=True)
  is_active           = models.BooleanField(default=True)
  created_at          = models.DateTimeField(auto_now_add=True)
  updated_at          = models.DateTimeField(auto_now=True)

  def __str__(self):
    return f"{self.first_name} {self.last_name}"

  class Meta:
    verbose_name_plural = "Owner's info"

class OwnerAddress(models.Model):
  user              = models.OneToOneField(VehicleOwner, on_delete=models.CASCADE, unique=True)
  street_name       = models.CharField(max_length=100)
  section           = models.CharField(max_length=100)
  area            = models.CharField(max_length=50, blank=True, null=True)
  area_code         = models.CharField(max_length=10, blank=True, null=True)
  created_at        = models.DateTimeField(auto_now_add=True)
  updated_at        = models.DateTimeField(auto_now=True)

  def __str__(self):
    return f"{self.user} {self.street_name}"

  class Meta:
    verbose_name_plural = "Customers Address"