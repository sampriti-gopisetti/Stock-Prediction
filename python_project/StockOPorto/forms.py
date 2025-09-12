from django import forms
from .models import stock


class StockForm(forms.ModelForm):
    class Meta:
        model = stock
        fields = ['sname', 'price', 'quantity', 'date']
        widgets = {
            'date': forms.DateInput(attrs={'type': 'date'})
        }
