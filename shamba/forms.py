
from django.forms import ModelForm
from .models import Field
from django.contrib.auth.forms import UserCreationForm
from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.models import User

# class WorkOrderForm(ModelForm):
#     customer = forms.ModelChoiceField(queryset=Customer.objects.all(), empty_label="Select a customer")
#     class Meta:
#         model = WorkOrder
#         fields = '__all__'


class FieldForm(ModelForm):
    class Meta:
        model= Field
        fields='__all__'



class CreateuserForm(UserCreationForm):
    class Meta:
        model = User
        fields=['username','email','password1','password2']
