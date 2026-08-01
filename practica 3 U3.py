class Calculadora:
    def __init__(self, marca):
        self.marca = marca
        
        try:
            with open("historial.txt", "r") as f:
                self.lista_historial = [linea.strip() for linea in f.readlines()]
        except FileNotFoundError:
            self.lista_historial = [] 

    def guardar_en_archivo(self, texto):
        
        with open("historial.txt", "a") as f:
            f.write(texto + "\n")

    def sumar(self, a, b):
        res = a + b 
        operacion = f'{a} + {b} = {res}'
        self.lista_historial.append(operacion)
        self.guardar_en_archivo(operacion)
        return res
        
    def restar(self, a, b):  
        res = a - b
        operacion = f'{a} - {b} = {res}'
        self.lista_historial.append(operacion)
        self.guardar_en_archivo(operacion) 
        return res

    def multiplicar(self, a, b):
        res = a * b
        operacion = f'{a} x {b} = {res}'
        self.lista_historial.append(operacion)
        self.guardar_en_archivo(operacion) 
        return res
        
    def ver_historial(self):  
        print(f'------- Historial de la calculadora {self.marca}')
        for op in self.lista_historial: 
            print('   ', op)


calc = Calculadora('MG')
print(calc.sumar(1000, 30))
print(calc.restar(2000,500))
print(calc.multiplicar(7, 5))
calc.ver_historial()