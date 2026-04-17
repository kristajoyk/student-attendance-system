from django import forms
from .models import Guest
import re

class GuestForm(forms.ModelForm):
    class Meta:
       model = Guest
       fields = '__all__'

    def clean_first_name(self):
        value = self.cleaned_data.get('first_name', '').strip()
        if not value:
             raise forms.ValidationError("First name cannot be blank.")
        if len(value) <= 2:
             raise forms.ValidationError("First name must be more than 2 characters.")
        if not re.match(r'^[A-Za-z]+$', value):
             raise forms.ValidationError("First name must contain alphabets only.")
        return value

    def clean_last_name(self):
        value = self.cleaned_data.get('last_name', '').strip()
        if not value:
            raise forms.ValidationError("Last name cannot be blank.")
        if len(value) <= 2:
            raise forms.ValidationError("Last name must be more than 2 characters.")
        if not re.match(r'^[A-Za-z]+$', value):
            raise forms.ValidationError("Last name must contain alphabets only.")
        return value

    def clean_phone_number(self):
        value = self.cleaned_data.get('phone_number', '').strip()
        if not value:
            raise forms.ValidationError("Phone number cannot be blank.")
        return value

    def clean(self):
        cleaned_data = super().clean()
        check_in = cleaned_data.get('check_in_date')
        check_out = cleaned_data.get('check_out_date')
        if check_in and check_out and check_out <= check_in:
            raise forms.ValidationError("Check-out date must be after check-in date.")
        return cleaned_data
