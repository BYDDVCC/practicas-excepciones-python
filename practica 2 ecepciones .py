def obtener_color(indice):
    colores = ["rojo", "verde", "azul"]
    try:
        return colores[indice]
    except IndexError:
        
        print(f"no sobrino! Ese índice no existe. tenemos {len(colores)} colores disponibles.")
        return None

# Ejemplos para probar la función:
print(obtener_color(1))  
print(obtener_color(10))  