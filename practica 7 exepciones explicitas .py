def vender(inventario, medicamento, cantidad):
    stock_actual = inventario[medicamento]
    
    if cantidad > stock_actual:
        
        raise ValueError(f"No tenemos suficiente medicamento '{medicamento}'. Disponible: {stock_actual}")
    
    inventario[medicamento] -= cantidad
    print(f"BIEN SOBRINO! Se vendieron {cantidad} unidades de '{medicamento}'.")
    print(f"Stock restante: {inventario[medicamento]}")

mi_inventario = {"paracetamol": 10}

try:

    vender(mi_inventario, "paracetamol", 4)
    print("-" * 30)

    vender(mi_inventario, "paracetamol", 8)
    
except ValueError as error:
    
    print(f"Error en la venta: {error}")