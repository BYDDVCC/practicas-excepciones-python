import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk  
import winsound  # <-- Usamos la librería nativa de Windows (¡No requiere instalación!)
import threading # Para que los sonidos no congelen la interfaz al sonar

# Función para reproducir sonidos en segundo plano de forma segura
def reproducir_sonido(archivo):
    def play():
        try:
            # winsound.SND_FILENAME indica que es un archivo, SND_ASYNC evita que la app se trabe
            winsound.PlaySound(archivo, winsound.SND_FILENAME | winsound.SND_ASYNC)
        except Exception:
            pass
    # Usamos un hilo (thread) para que el sonido suene al instante sin congelar la ventana
    threading.Thread(target=play, daemon=True).start()

class Alumno:
    def __init__(self, nombre, c1, c2, c3, c4, c5):
        self.nombre = nombre
        self.c1 = c1
        self.c2 = c2
        self.c3 = c3
        self.c4 = c4
        self.c5 = c5

    def calcular_promedio(self):
        suma = self.c1 + self.c2 + self.c3 + self.c4 + self.c5
        return suma / 5

def presionar_boton():
    reproducir_sonido("snd_select.wav") # Sonido de clic estilo Undertale
    
    try:
        nombre = entrada_nombre.get().upper()
        if not nombre:
            reproducir_sonido("snd_blook.wav")
            messagebox.showwarning("Incompleto", "* (No puedes registrar a un humano sin nombre. Te llena de dudas.)")
            return
            
        nota1 = float(entrada_c1.get())
        nota2 = float(entrada_c2.get())
        nota3 = float(entrada_c3.get())
        nota4 = float(entrada_c4.get())
        nota5 = float(entrada_c5.get())
        
        nuevo_alumno = Alumno(nombre, nota1, nota2, nota3, nota4, nota5)
        promedio = nuevo_alumno.calcular_promedio()
        
        if promedio >= 9:
            estado = "¡Tu DETERMINACIÓN ha superado las expectativas! ❤"
            reproducir_sonido("snd_heal.wav")
        elif promedio >= 6:
            estado = "Has ganado algunos EXP. Sigues adelante."
            reproducir_sonido("snd_save.wav")
        else:
            estado = "Te has llenado de DETERMINACIÓN para volver a intentarlo. 💔"
            reproducir_sonido("snd_floweylaugh.wav")

        messagebox.showinfo("ESTADÍSTICAS", f"* HUMANO: {nuevo_alumno.nombre}\n\n* LVL / PROMEDIO: {promedio:.2f}\n\n* {estado}")
    except ValueError:
        reproducir_sonido("snd_damage.wav")
        messagebox.showerror("Error", "* (Ese número no existe en el subsuelo. Intenta de nuevo.)")

# Función para el sonido de teclado
def sonido_teclado(event):
    if event.keysym not in ["BackSpace", "Return", "Tab", "Shift_L", "Shift_R"]:
        reproducir_sonido("snd_text.wav")

# Ventana Principal
ventana = tk.Tk()
ventana.title("UNDERTALE - Registro de Almas")
ventana.geometry("400x670") 
ventana.configure(bg="#000000")

# Cargar Banner
try:
    imagen_original = Image.open("undertale_banner.png") 
    imagen_rediseñada = imagen_original.resize((360, 110))
    foto = ImageTk.PhotoImage(imagen_rediseñada)
    etiqueta_imagen = tk.Label(ventana, image=foto, bg="#000000")
    etiqueta_imagen.pack(pady=15)
except FileNotFoundError:
    tk.Label(ventana, text="UNDERTALE", bg="#000000", fg="#ffff00", font=("Courier New", 28, "bold")).pack(pady=15)
    tk.Label(ventana, text="~ STATS MONITOR ~", bg="#000000", fg="#ffffff", font=("Courier New", 10, "bold")).pack(pady=2)

fuente_retro = ("Courier New", 11, "bold")
fuente_boton = ("Courier New", 14, "bold")

# Entrada Nombre
tk.Label(ventana, text="* NOMBRE DEL HUMANO:", bg="#000000", fg="#ffffff", font=fuente_retro, anchor="w").pack(pady=5, padx=20, fill="x")
entrada_nombre = tk.Entry(ventana, font=fuente_retro, justify="center", bd=3, bg="#000000", fg="#ffffff", insertbackground="white", highlightthickness=2, highlightbackground="#ffffff", highlightcolor="#ffff00", relief="flat")
entrada_nombre.pack(pady=5, ipady=3)
entrada_nombre.bind("<Key>", sonido_teclado)

tk.Label(ventana, text="------------------------", bg="#000000", fg="#ffffff").pack()
tk.Label(ventana, text="* CALIFICACIONES (STATS):", bg="#000000", fg="#ff0000", font=fuente_retro, anchor="w").pack(pady=10, padx=20, fill="x")

# Inputs Calificaciones
entradas = []
for i in range(1, 6):
    fila = tk.Frame(ventana, bg="#000000")
    fila.pack(pady=5, padx=40, fill="x")
    
    tk.Label(fila, text=f"  Prueba {i}:", bg="#000000", fg="#ffffff", font=fuente_retro, width=12, anchor="w").pack(side="left")
    entrada = tk.Entry(fila, font=fuente_retro, justify="center", width=8, bd=2, bg="#000000", fg="#ffffff", insertbackground="white", highlightthickness=1, highlightbackground="#ffffff", highlightcolor="#ffff00", relief="flat")
    entrada.pack(side="left", padx=5)
    entrada.bind("<Key>", sonido_teclado)
    entradas.append(entrada)

entrada_c1, entrada_c2, entrada_c3, entrada_c4, entrada_c5 = entradas

tk.Label(ventana, text="------------------------", bg="#000000", fg="#ffffff").pack(pady=10)

# Botón Calcular
boton_calcular = tk.Button(
    ventana, 
    text="🧡 [ CALCULAR ]", 
    command=presionar_boton,
    bg="#000000", 
    fg="#ff9900", 
    font=fuente_boton,
    activebackground="#ff9900",
    activeforeground="#000000",
    bd=3,
    relief="solid",
    highlightthickness=2,
    cursor="heart",
    padx=20,
    pady=8
)
boton_calcular.pack(pady=15)

tk.Label(ventana, text="* Mantén tu DETERMINACIÓN.", bg="#000000", fg="#888888", font=("Courier New", 9, "italic")).pack(side="bottom", pady=15)

ventana.mainloop()