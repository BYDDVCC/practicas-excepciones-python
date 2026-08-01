import sqlite3

database_name = "base_dos.db"


def obtener_conexion():
    """decuelve un objeto de conexion listo para usar"""
    return sqlite3.connect(database_name)


def inicializar_base_datos():
    """crea las tablas necesarias si no existen"""
    conexion = obtener_conexion()

    cursor = conexion.cursor()
    cursor.execute("""
                   create table if not exists productos (
                   id integer primary key autoincrement,
                   nombre text not null,
                   precio real not null, 
                   inventario integer default 0
                   )
                   """)
    conexion.commit()
    cursor.close()
    conexion.close()


# si ejecutas este archivo por error, inicializa la BD
if __name__ == "__main__":
    inicializar_base_datos()
    print("base de datos inicializada correctamente.")


# --- SEGUNDA PARTE (CRUD) ---

from conexion import obtener_conexion
import sqlite3


def insertar_producto(nombre, precio, inventario):
    """instertar un nuevo producto en la tabla."""
    conexion = obtener_conexion()
    try:
        cursor = conexion.cursor()
        cursor.execute(
            "insert into productos (nombre, precio, inventario) values (?,?,?)",
            (nombre, precio, inventario),
        )
        conexion.commit()
        return True
    except sqlite3.Error:
        conexion.rollback()
        return False
    finally:
        cursor.close()
        conexion.close()


def obtener_todos_los_productos():
    """recupera la lista completa de productos."""
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    cursor.execute("select id, nombre, precio,inventario from productos")

    productos = cursor.fetchall()
    cursor.close()
    conexion.close()
    return productos


# --- TERCERA PARTE (MENÚ PRINCIPAL) ---

import conexion
import consultas


def menu_principal():
    # 1. asegurar que la base de datos exista al arrancar
    conexion.inicializar_base_datos()

    while True:
        print("\n=== sistema de inventario ===")
        print("1. ver productos")
        print("2. agregar producto")
        print("3. salir")

        opcion = input("selecciona una opcion: ")

        if opcion == "1":
        
            productos = consultas.obtener_todos_los_productos()
            print("\n--- productos registrados---")
            for p in productos:
                
                print(f"ID: {p[0]} | {p[1]} - ${p[2]:.2f} (stock: {p[3]})")

        elif opcion == "2":
        
            nombre = input("nombre del producto: ")  
            precio = float(input("precio: "))

            
            inventario = int(input("cantidad en stock: "))

            
            exito = consultas.insertar_producto(nombre, precio, inventario)
            if exito:
                print("¡producto guardado exitosamente!")  
            else:
                print("error al guardar el producto")

        elif opcion == "3":
            print("saliendo del sistema...")
            break
        else:
            print("opcion invalida. intenta de nuevo.")


# punto de entrada unico del programa

if __name__ == "__main__":
    menu_principal()