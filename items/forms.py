from django import forms
from .models import Category, Item


class itemForm(forms.ModelForm):
  class Meta:
    model = Item 
    fields = ['category', 'name', 'description', 'price', 'image']

class updateItemForm(forms.ModelForm):
  class Meta:
    model = Item 
    fields = ['category', 'name', 'description', 'price', 'image', 'is_sold']