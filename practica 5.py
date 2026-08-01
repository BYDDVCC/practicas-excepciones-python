class Calculadora:
    def __init__(self, marca):
        self.marca = marca
        self.lista_historial = [] 

    def sumar(self, a, b):
        res = a + b 
        self.lista_historial.append(f'{a} + {b} = {res}')
        return res
        
    def restar(self, a, b):  
        res = a - b
        self.lista_historial.append(f'{a} - {b} = {res}') 
        return res

    def multiplicar(self, a, b):
        res = a * b
        self.lista_historial.append(f'{a} x {b} = {res}') 
        return res
        
    def ver_historial(self):  
        print(f'------- Historial de la calculadora {self.marca}')
        
        for op in self.lista_historial: 
            print('   ', op)


calc = Calculadora('MG')
print(calc.sumar(10, 0))
print(calc.restar(25, 7))
print(calc.multiplicar(7, 5))
calc.ver_historial()