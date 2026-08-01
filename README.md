# 🐍 Prácticas de Python: Manejo de Excepciones, Bases de Datos y GUI

Este repositorio reúne una colección de prácticas desarrolladas en Python, enfocadas en el control y gestión de errores en tiempo de ejecución (`try`, `except`, `finally`, `raise`), la manipulación de bases de datos relacionales con **SQLite3** y el desarrollo de interfaces gráficas con **Tkinter**.

---

## 📋 Requisitos Previos

* **Lenguaje:** Python
* **Versión recomendada:** `Python 3.10.x` o superior *(compatible con Python 3.11 / 3.12)*
* **Librerías externas:** `Pillow` (para la gestión de imágenes en la GUI)

---

## 📁 Estructura del Proyecto

```text
.
├── practica 1 U3_conexion_test.py         # Conexión inicial a SQLite3 y manejo de sqlite3.Error
├── practica 2 ecepciones .py               # Captura de IndexError al acceder a listas
├── practica 2 U3 Menu .py                 # Sistema CRUD modular con SQLite3 y menú
├── practica 3 ecepciones .py               # Búsqueda segura en diccionarios con KeyError
├── practica 3 U3.py                       # Clase Calculadora con lectura/escritura de archivos
├── practica 4 (sin interface) .py         # Clase Alumno y cálculo de promedios
├── practica 4 ecepciones .py               # Validación de entradas numéricas con ValueError
├── practica 5 (ya con interfaz) .py       # Interfaz gráfica Tkinter temática con audio y Pillow
├── practica 5 exepciones .py              # Manejo de TypeError al sumar tipos incompatibles
├── practica 10 excepciones ecenciales .py  # Validación explícita de correos usando raise ValueError
└── README.md                              # Documentación general del repositorio
```

---

## 🛠️ Excepciones Tratadas en las Prácticas

| Excepción | Contexto de Uso |
| :--- | :--- |
| **`ValueError`** | Captura de datos de tipo incorrecto (ej. texto cuando se esperaba edad) y validaciones personalizadas con `raise` (ej. símbolo `@` en correo)[cite: 11]. |
| **`TypeError`** | Control de operaciones no válidas entre tipos de datos incompatibles. |
| **`IndexError`** | Manejo de intentos de acceso a índices fuera de rango en listas. |
| **`KeyError`** | Búsqueda y consulta segura de claves dentro de diccionarios. |
| **`FileNotFoundError`** | Control al intentar abrir archivos de historial o imágenes que no existen. |
| **`sqlite3.Error`** | Manejo de fallos en transacciones con bases de datos y reversión (`rollback`). |

---

## 🚀 Cómo Ejecutar

1. **Clonar el repositorio:**
   ```bash
   git clone [https://github.com/BYDDVCC/practicas-excepciones-python.git](https://github.com/BYDDVCC/practicas-excepciones-python.git)
   cd practicas-excepciones-python
   ```

2. **Instalar librería requerida (para la GUI):**
   ```bash
   pip install Pillow
   ```

3. **Ejecutar cualquier práctica:**
   ```bash
   python "practica 10 excepciones ecenciales .py"
   ```