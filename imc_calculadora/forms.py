from django import forms

class IMC_CalculadoraForm(forms.Form):
    peso = forms.FloatField(
        label='Peso',
        min_value=0.01,
        widget=forms.NumberInput(attrs={
            'class': 'w-full px-3 py-3 border border-gray-300 rounded-lg text-sm outline-none focus:border-indigo-500 transition-colors',
            'placeholder': 'Ingrese su peso en kilogramos'
        })
    )
    
    altura = forms.FloatField(
        label='Altura',
        min_value=0.01,
        widget=forms.NumberInput(attrs={
            'class': 'w-full px-3 py-3 border border-gray-300 rounded-lg text-sm outline-none focus:border-indigo-500 transition-colors',
            'placeholder': 'Ingrese su altura en metros'
        })
    )