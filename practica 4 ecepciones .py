def pedir_edad():
    while True:
        try:
            
            entrada = input("Por favor, introduce tu edad mijo : ")
        
            edad = int(entrada)
            
            return edad
        except ValueError:
            
            print("¡EEEE... ESTA MAL!!, Debes ingresar un número con dígitos. Inténtalo de nuevo pequeño.\n")

# Para probar la función en tu Visual Studio:
edad_usuario = pedir_edad()
print(f"Gracias mijo. Tu edad registrada es: {edad_usuario}")