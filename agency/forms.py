from django import forms
from .models import Candidate

class CandidateForm(forms.ModelForm):
    class Meta:
        model = Candidate
        fields = ['full_name','age', 'email', 'phone', 'city', 'telegram']
        widgets = {
            'full_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ваше ПІБ'}),
            'age': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Ваш вік'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'example@mail.com'}),
            'phone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '+380...'}),
            'city': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ваше місто'}),
            'telegram': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '@username'}),
        }