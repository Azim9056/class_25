from django.forms import fields
from django import forms
from tasks.models import TaskModel,ProfileModel,ProductModel

class TaskForm(forms.ModelForm):
  class Meta:
    model=TaskModel
    fields='__all__'
    exclude=['created_by']
    widgets={
      'due_date':forms.DateInput(attrs={
        'class':'form-control',
        'type':'date',
      })
    }

class ProfileForm(forms.ModelForm):
  class Meta:
    model=ProfileModel
    fields='__all__'
    exclude=['user']
    widgets={
      'dob':forms.DateInput(attrs={
        'type':'date'
      })
    }
    
class ProductForm(forms.ModelForm):
  class Meta:
    model=ProductModel
    fields='__all__'
    exclude=['total_amount',created]