from django import forms
from .models import movie


class MovieForm(forms.ModelForm):
    class Meta:
        model = movie
        fields = '__all__'
        widgets = {
            'release_date': forms.DateInput(attrs={'type': 'date'}),
        }