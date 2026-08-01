def registrar_nota(nota):
    
    if nota < 0 or nota > 10:
        raise ValueError("mira sobrino, la nota tiene uque estar estrictamente entre 0.0 y 10.0")
    
    print(f"Nota registrada con éxito padre!: {nota}")

try:
    registrar_nota(8.5)  
    registrar_nota(11.0)  
except ValueError as error:
    print(f"EEEEE!! ESTA MAAAL: {error}")