from django import forms

from .ml_utils import COVER_OPTIONS

GENDER_CHOICES = [
    ('male', 'Male'),
    ('female', 'Female'),
]

COVER_CHOICES = [(c, f'₹{c} Lakhs') for c in COVER_OPTIONS]


class PredictionForm(forms.Form):
    age = forms.IntegerField(
        min_value=1,
        max_value=100,
        label='Age',
        widget=forms.NumberInput(attrs={
            'class': 'form-control hs-input',
            'placeholder': 'e.g. 32',
        }),
    )
    gender = forms.ChoiceField(
        choices=GENDER_CHOICES,
        label='Gender',
        widget=forms.Select(attrs={'class': 'form-select hs-input'}),
    )
    cover = forms.ChoiceField(
        choices=COVER_CHOICES,
        label='Health Insurance Cover',
        widget=forms.Select(attrs={'class': 'form-select hs-input'}),
    )
    height = forms.FloatField(
        min_value=50,
        max_value=250,
        label='Height (cm)',
        widget=forms.NumberInput(attrs={
            'class': 'form-control hs-input',
            'placeholder': 'e.g. 172',
            'step': '0.1',
        }),
    )
    weight = forms.FloatField(
        min_value=10,
        max_value=300,
        label='Weight (kg)',
        widget=forms.NumberInput(attrs={
            'class': 'form-control hs-input',
            'placeholder': 'e.g. 68',
            'step': '0.1',
        }),
    )
