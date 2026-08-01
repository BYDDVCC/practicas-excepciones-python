def sumar(a, b):
    try:
        return a + b
    except TypeError:
        
        print(f"NONONONO!! No se puede sumar {type(a).__name__} con {type(b).__name__}.")
        print("Checale bien que ambos valores sean números.")
        return None

print(sumar(5, 10))    
print(sumar(5, "10"))  