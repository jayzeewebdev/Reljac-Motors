from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import RegexValidator
from django.conf import settings

class ProfileAccount(AbstractUser):
    ROLE_CHOICES = [
        ('OWNER', 'owner'),
        ('MANAGER', 'manager'),
        ('HR', 'hr'),
        ('RECEPTIONIST', 'receptionist'),
        ('SUPERVISOR', 'supervisor'),
        ('MECHANIC', 'mechanic'),
        ('ACCOUNTANT', 'accountant'),
    ]

    email           = models.EmailField(unique=True)
    contact_details = models.CharField(max_length=20, blank=True, null=True)
    national_id     = models.CharField(
        max_length=13,
        unique=True,
        blank=True,
        null=True,  # <-- Added missing comma here
        validators=[
            RegexValidator(
                regex=r'^\d{13}$',
                message="National ID must be exactly 13 digits.",
            )
        ],
    )
    profile_pic     = models.ImageField(upload_to='images/pictures', blank=True, null=True)
    role            = models.CharField(max_length=20, choices=ROLE_CHOICES)
    created_at      = models.DateTimeField(auto_now_add=True)
    updated_at      = models.DateTimeField(auto_now=True)

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username', 'first_name', 'last_name']

    def owner_permission(self):
        return self.role in [
            'OWNER', 'MANAGER'
        ]

    def add_customers(self):
        return self.role in [
            'OWNER', 'MANAGER', 'HR', 'RECEPTIONIST'
        ]

    class Meta:
        verbose_name_plural = 'Profile Account'
        
    def __str__(self):
        return self.email

class Address(models.Model):
    user              = models.OneToOneField(
                      settings.AUTH_USER_MODEL, 
                      on_delete=models.CASCADE, 
                      related_name='address'
        )
    street_name       = models.CharField(max_length=100, blank=True, null=True)
    suburb            = models.CharField(max_length=50, blank=True, null=True)
    city              = models.CharField(max_length=50, blank=True, null=True)
    code              = models.CharField(max_length=10, blank=True, null=True)
    created_at        = models.DateTimeField(auto_now_add=True)
    updated_at        = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name_plural = 'Addresses'

    def __str__(self):
        return f"{self.user.email} - {self.street_name or 'No Street'}"