# 1. no cuenta con una interfaz 
class Alumno:
    def __init__(self, nombre, c1, c2, c3, c4, c5):
    
        self.nombre = nombre
        self.c1 = c1
        self.c2 = c2
        self.c3 = c3
        self.c4 = c4
        self.c5 = c5


    def calcular_promedio(self):
        suma = self.c1 + self.c2 + self.c3 + self.c4 + self.c5
        return suma / 5


alumno1 = Alumno("Ariel-Ortega", 8.5, 8.0, 6.5, 10.0, 9.0)


print(f"Alumno: {alumno1.nombre}")
print("-" * 30)
print(f"Calificación 1: {alumno1.c1}")
print(f"Calificación 2: {alumno1.c2}")
print(f"Calificación 3: {alumno1.c3}")
print(f"Calificación 4: {alumno1.c4}")
print(f"Calificación 5: {alumno1.c5}")
print("-" * 30)


promedio_final = alumno1.calcular_promedio()
print(f"Promedio Final: {promedio_final:.2f}")