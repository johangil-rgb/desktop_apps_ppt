from tkinter import *
import random
import os
import math

# -----------------------
# Colores
# -----------------------
AZUL = "#1D4ED8"
TEXTO = "#1A2233"
BLANCO = "white"
VERDE = "#16A34A"
ROJO = "#DC2626"

# -----------------------
# Rutas
# -----------------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

OPCIONES = ["piedra", "papel", "tijera"]

puntos_jugador = 0
puntos_pc = 0


def cargar_imagen(nombre, tamano):
    # Buscar primero en la carpeta del programa
    ruta = os.path.join(BASE_DIR, f"{nombre}.png")

    #imagenes
    
    img = PhotoImage(file=ruta)
    factor = max(1, math.ceil(max(img.width(), img.height()) / tamano))
    return img.subsample(factor, factor)

def jugar(jugada):
    global puntos_jugador, puntos_pc

    pc = random.choice(OPCIONES)

    lbl_jugador.config(image=imagenes[jugada])
    lbl_pc.config(image=imagenes[pc])

    if jugada == pc:
        texto = "Empate"
        color = TEXTO

    elif (
        (jugada == "piedra" and pc == "tijera") or
        (jugada == "papel" and pc == "piedra") or
        (jugada == "tijera" and pc == "papel")):
        texto = "¡Ganaste!"
        color = VERDE
        puntos_jugador += 1

    else:
        texto = "Ganó la PC"
        color = ROJO
        puntos_pc += 1

    lbl_resultado.config(text=texto, fg=color)
    lbl_marcador.config(text=f"Tú: {puntos_jugador}   PC: {puntos_pc}")


ventana = Tk()
ventana.title("Piedra, Papel o Tijera")
ventana.geometry("420x430")
ventana.configure(bg="white")
ventana.resizable(False, False)

Label(
    ventana,
    text="Piedra, Papel o Tijera",
    bg=BLANCO,fg=TEXTO,font=("Segoe UI", 16, "bold")).pack(pady=10)

lbl_marcador = Label(
    ventana,
    text="Tú: 0   PC: 0",
    bg=BLANCO,fg=AZUL,font=("Segoe UI", 12, "bold"))
lbl_marcador.pack()



frame_imgs = Frame(ventana, bg=BLANCO)
frame_imgs.pack(pady=15)

imagenes = {op: cargar_imagen(op, 130) for op in OPCIONES}

lbl_jugador = Label(frame_imgs, bg=BLANCO)
lbl_jugador.grid(row=0, column=0, padx=20)

Label(frame_imgs,text="VS",bg=BLANCO,fg=TEXTO,font=("Segoe UI", 14, "bold")).grid(row=0, column=1)

lbl_pc = Label(frame_imgs, bg=BLANCO)
lbl_pc.grid(row=0, column=2, padx=20)

lbl_resultado = Label(
    ventana,text="Elige tu jugada",bg=BLANCO,fg=TEXTO,font=("Segoe UI", 13, "bold"))
lbl_resultado.pack(pady=5)

frame_botones = Frame(ventana, bg=BLANCO)
frame_botones.pack(pady=15)

imagenes_botones = {op: cargar_imagen(op, 90) for op in OPCIONES}

for i, op in enumerate(OPCIONES):
    Button(
        frame_botones,
        image=imagenes_botones[op],
        relief=FLAT,bd=0,cursor="hand2",command=lambda o=op: jugar(o)).grid(row=0, column=i, padx=10)

ventana.mainloop()