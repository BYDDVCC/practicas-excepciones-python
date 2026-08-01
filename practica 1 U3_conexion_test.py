import sqlite3  

def gestionar_base_datos():  # Corregido: 'gestionar_base_datos' y faltaban los ':'
    # 1. conectar a la base de datos (se crea el archivo si no existe)
    conexion = sqlite3.connect("mi_negocio.db")  # Corregido: 'sqlite3'

    try:
        # 2. crear el objeto cursor para ejecutar comandos SQL
        cursor = conexion.cursor()  # Corregido: 'cursor()'

        # 3. crear una tabla (con clave primaria autoincremental)
        # Corregido: 'IF NOT EXISTS' y se agregó la coma faltante después de 'real NOT NULL'
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS productos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            precio REAL NOT NULL,
            inventario INTEGER DEFAULT 0
        )
        """)
        print("Tabla 'productos' creada exitosamente.")

        # 4. insertar datos (usamos tuplas y marcadores '?' por seguridad)
        nuevos_productos = [
            ("laptop", 899.99, 15),
            ("teclado mecanico", 75.50, 30),
            ("raton inalambrico", 25.00, 50),
            ("monitor 4k", 349.99, 8)
        ]

        # ejecutemany inserta una lista completa de registros de golpe
        
        cursor.executemany("""
        INSERT INTO productos (nombre, precio, inventario)
        VALUES (?, ?, ?)
        """, nuevos_productos)

        # guardar los cambios
        conexion.commit()
        print(f"Se insertaron {cursor.rowcount} productos con éxito.")

        print("\n--- lista de productos en la base de datos ---")
        cursor.execute("SELECT id, nombre, precio, inventario FROM productos")

        filas = cursor.fetchall()

        for fila in filas: 
            id_prod, nombre, precio, stock = fila
            
            print(f"ID: {id_prod} | {nombre} - ${precio:.2f} (stock: {stock})") 

    except sqlite3.Error as error:  
        print(f"Ocurrió un error con la base de datos sobrino: {error}")
        conexion.rollback()

    finally:
        
        cursor.close()
        conexion.close()
        print("\nConexión a la base de datos cerrada de forma segura.")

if __name__ == "__main__": 
    gestionar_base_datos()  