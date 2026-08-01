def consultar_inventario(medicamento):
    inventario = {"paracetamol": 50, "ibuprofeno": 20}
    try:
        
        return inventario[medicamento]
    except KeyError:
        
        print(f"El medicamento '{medicamento}' no está registrado en el doctor simi mijo.")
        return None

# Ejemplos para probar la función:
print(consultar_inventario("paracetamol"))  
print(consultar_inventario("aspirina"))     