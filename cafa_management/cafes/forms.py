
from django import forms
from .models import CafeItem


class CafeItemForm(forms.ModelForm):

    class Meta:
        model = CafeItem
        fields = '__all__'

    def clean_price(self):
        price = self.cleaned_data['price']

        if price <= 0:
            raise forms.ValidationError(
                "Price must be greater than zero."
            )

        return price

from django import forms

from .models import CafeItem, Category


class CafeItemForm(forms.ModelForm):

    class Meta:
        model = CafeItem
        fields = '__all__'

    def clean_price(self):
        price = self.cleaned_data['price']

        if price <= 0:
            raise forms.ValidationError(
                "Price must be greater than zero"
            )

        return price


class CategoryForm(forms.ModelForm):

    class Meta:
        model = Category
        fields = '__all__'
