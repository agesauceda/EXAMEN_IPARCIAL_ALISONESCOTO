import math

class IMC_Calculadora:
    
    def __init__(self, peso, altura):
        if peso <= 0:
            raise ValueError("El peso debe ser mayor a 0")
        if altura <= 0:
            raise ValueError("La altura debe ser mayor a 0")
        
        self.peso = peso
        self.altura = altura
    
    def calcular_imc(self):

        # Fórmula manual: IMC = peso / (altura²)
        return round(self.peso / (self.altura ** 2), 2)
    
    def obtener_categoria(self):
        imc = self.calcular_imc()
        
        if imc < 18.5:
            return "Bajo peso"
        elif 18.5 <= imc < 25:
            return "Peso normal"
        elif 25 <= imc < 30:
            return "Sobrepeso"
        else:  
            return "Obesidad"
    
    def obtener_colorcategoria(self):
        imc = self.calcular_imc()
        
        if imc < 18.5:
            return "blue"  
        elif 18.5 <= imc < 25:
            return "green"  
        elif 25 <= imc < 30:
            return "yellow" 
        else:
            return "red"
    
    def obtener_resultados(self):
        return {
            'peso': self.peso,
            'altura': self.altura,
            'imc': self.calcular_imc(),
            'categoria': self.obtener_categoria(),
            'color': self.obtener_colorcategoria()
        }