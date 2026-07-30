from tkinter import *
import random
import os
import math

# =======================
# Colores
# =======================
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

    # Si no existe, buscar en la carpeta img
    if not os.path.exists(ruta):
        ruta = os.path.join(BASE_DIR, "img", f"{nombre}.png")

    # Si tampoco existe, mostrar error
    if not os.path.exists(ruta):
        raise FileNotFoundError(
            f"No se encontró la imagen '{nombre}.png'.\n\n"
            f"Puedes ponerla:\n"
            f"1. En la misma carpeta que ppt_simple.py\n"
            f"2. Dentro de una carpeta llamada 'img'"
        )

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
        (jugada == "tijera" and pc == "papel")
    ):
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
ventana.configure(bg=BLANCO)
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