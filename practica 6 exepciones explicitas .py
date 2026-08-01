def registrar_edad(edad):
    if edad < 0:
        
        raise ValueError("como crees mijo, la edad no puede ser negativa")
    
    print(f"Edad registrada con éxito padre santo!: {edad}")

try:
    registrar_edad(25)  
    registrar_edad(-5)  
except ValueError as error:
    
    print(f"EEEEEE!!! ESTA MAL: {error}")