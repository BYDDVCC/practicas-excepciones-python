def validar_correo(correo):
    
    if "@" not in correo:
        raise ValueError("te falta algo sobrino! (falta el símbolo '@')")
    
    
    print(f"¡eso!! correo '{correo}' validado con éxito!")


try:
    validar_correo("usuario@correo.com") 
    validar_correo("usuario.com")         
except ValueError as error:
    print(f"EEEEE ESTA: {error}")