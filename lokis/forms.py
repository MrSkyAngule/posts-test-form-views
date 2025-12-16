from django import forms
from django.forms.models import ModelForm
from .models import doca

class gui(forms.Form):
    name = forms.CharField(label="Name", max_length=100)
    last_name = forms.CharField(label="Last Name", max_length=100)

class docas(forms.ModelForm):
    class Meta:
        model = doca
        fields = ['docfile', 'description']