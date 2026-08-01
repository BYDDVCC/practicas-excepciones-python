class StockInsuficienteError(Exception):
    pass

def vender(inventario, medicamento, cantidad):
    stock_actual = inventario[medicamento]
    
    if cantidad > stock_actual:
        
        faltantes = cantidad - stock_actual
        
        raise StockInsuficienteError(
            f"No tenemos mucho '{medicamento}'. Te faltan {faltantes} unidades."
        )
    

    inventario[medicamento] -= cantidad
    print(f"Bien sobrino: Se vendieron {cantidad} unidades de '{medicamento}'.")
    print(f"Stock restante: {inventario[medicamento]}")

mi_inventario = {"paracetamol": 10}

try:

    vender(mi_inventario, "paracetamol", 15)
    
except StockInsuficienteError as error:
    
    print(f"¡QUECREEN HIJOS! SE CAYO EL SISTEMA! {error}")