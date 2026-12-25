from django import forms
from django.forms.models import ModelForm
from .models import ProfileAccount
from django.contrib.auth.forms import UserCreationForm

class ProfileAccountForm(UserCreationForm):
  class Meta:
    model = ProfileAccount
    fields = [
        "username",
        "first_name",
        "last_name",
        "email",
        "contact_details",
        "national_id",
        "profile_pic",
        "role",
    ]

class ProfileEditingForm(ModelForm):
  class Meta:
    model = ProfileAccount
    exclude = ('password',)
    fields = [
            "username",
            "first_name",
            "last_name",
            "email",
            "contact_details",
            "national_id",
            "profile_pic",
            "role",
        ]