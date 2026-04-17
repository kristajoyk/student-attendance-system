from django import forms
from .models import Payment

class PaymentForm(forms.ModelForm):
    class Meta:
        model = Payment
        fields = '__all__'

    def clean_amount(self):
        amount = self.cleaned_data.get('amount')
        if amount is None:
            raise forms.ValidationError("Amount cannot be blank.")
        if amount < 0:
            raise forms.ValidationError("Amount must be greater than zero.")
        return amount
    
    def clean_payment_date(self):
        date = self.cleaned_data.get('payment_date')
        if not date:
            raise forms.ValidationError("Payment date cannot be blank.")
        return date   