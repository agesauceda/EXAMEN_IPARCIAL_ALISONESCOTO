from django.shortcuts import render
from .forms import IMC_CalculadoraForm
from .calculadora_utils import IMC_Calculadora

def imc_calculadora_view(request):
    resultados = None
    error = None
    alertas = []
    
    if request.method == 'POST':
        peso = request.POST.get('peso', '').strip()
        altura = request.POST.get('altura', '').strip()
        
        # Validaciones
        if not peso:
            alertas.append("Debe ingresar su peso")
        elif peso:
            try:
                peso_float = float(peso)
                if peso_float <= 0:
                    alertas.append("El peso debe ser un número positivo")
            except ValueError:
                alertas.append("El peso debe ser un número válido")
        
        if not altura:
            alertas.append("Debe ingresar su altura")
        elif altura:
            try:
                altura_float = float(altura)
                if altura_float <= 0:
                    alertas.append("La altura debe ser un número positivo")
            except ValueError:
                alertas.append("La altura debe ser un número válido")
        
        if not alertas:
            try:
                peso_float = float(peso)
                altura_float = float(altura)
                
                calculadora = IMC_Calculadora(peso_float, altura_float)
                resultados = calculadora.obtener_resultados()
                
            except ValueError as e:
                error = str(e)
            except Exception:
                error = "Ocurrió un error inesperado"
    
    return render(request, 'calculadora/calculadora.html', {
        'resultados': resultados,
        'error': error,
        'alertas': alertas
    })