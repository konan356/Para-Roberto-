import tkinter as tk
import random

# Dimensiones para Samsung A05s aproximado (simulación)
WIDTH = 450
HEIGHT = 700

corazones = []

def iniciar_corazones(canvas):
    corazones.clear()
    for _ in range(25):
        x = random.randint(20, WIDTH - 40)
        y = random.randint(20, HEIGHT - 400)
        tamaño = random.randint(14, 22)
        velocidad = random.uniform(1.7, 2.8)  # corregido el orden
        heart = canvas.create_text(x, y, text="♡", font=("Arial", tamaño), fill="#e91e63")
        corazones.append({"id": heart, "speed": velocidad})

def animar_corazones(canvas):
    for heart in corazones:
        canvas.move(heart["id"], 0, -heart["speed"])
        x, y = canvas.coords(heart["id"])
        if y < -50:
            new_x = random.randint(50, WIDTH - 50)
            canvas.coords(heart["id"], new_x, HEIGHT + 50)
    canvas.after(50, lambda: animar_corazones(canvas))

def mostrar_sorpresa():
    ventana_bienvenida.destroy()

    ventana_sorpresa = tk.Tk()
    ventana_sorpresa.title("Sorpresa para Roberto")
    ventana_sorpresa.geometry(f"{WIDTH}x{HEIGHT}")
    ventana_sorpresa.resizable(False, False)

    canvas = tk.Canvas(ventana_sorpresa, width=WIDTH, height=HEIGHT, bg="#fff0f5", highlightthickness=0)
    canvas.pack(fill="both", expand=True)

    iniciar_corazones(canvas)
    animar_corazones(canvas)

    # Título central arriba
    canvas.create_text(WIDTH//1, 100, text="Te amo ♡", font=("Helvetica", 15, "bold"), fill="#c2185b")

    # Frases centradas y espaciadas
    frases = [
        "Eres mi lugar feliz, mi paz en este mundo caótico.",
        "Cada momento contigo es un tesoro que guardo en mi corazón.",
        "Tu sonrisa ilumina hasta mis días más grises.",
        "No hay nada que me haga más feliz que estar a tu lado.",
        "Gracias por ser tú, por todo lo que eres para mí.",
        "A tu lado aprendí lo que significa amar de verdad.",
        "Contigo, todos los días son especiales.",
        "Te elijo hoy, mañana y siempre.",
        "Eres mi amor, mi mejor amigo, mi todo.",
        "Por ti, todo vale la pena. ♡"
    ]

    y_inicio = 300
    espacio = 45
    for i, frase in enumerate(frases):
        canvas.create_text(WIDTH//1, y_inicio + i*espacio, text=frase, font=("Helvetica", 5), fill="#880e4f")

    # Dedicatoria abajo centrada
    canvas.create_text(WIDTH//1, HEIGHT - 500, text="Esto es para Roberto ♡",
                       font=("Helvetica", 10, "bold"), fill="#b0004c")

    ventana_sorpresa.mainloop()

# Ventana bienvenida
ventana_bienvenida = tk.Tk()
ventana_bienvenida.title("Bienvenida para mi amor")
ventana_bienvenida.geometry(f"{WIDTH}x{HEIGHT}")
ventana_bienvenida.resizable(False, False)
ventana_bienvenida.config(bg="#ffe4ec")

# Texto bienvenida centrado con padding vertical
tk.Label(ventana_bienvenida, text="Bienvenido mi amor ♡", font=("Helvetica", 10, "bold"),
         bg="#ffe4ec", fg="#b30059").pack(pady=(100, 100))

tk.Label(ventana_bienvenida, text="Att: Carmen ♡", font=("Helvetica", 20),
         bg="#ffe4ec", fg="#99004d").pack(pady=(0, 60))

tk.Button(ventana_bienvenida, text="Hazle click♡", font=("Helvetica", 18, "bold"),
          bg="#f06292", fg="white", padx=25, pady=12,
          command=mostrar_sorpresa).pack()

ventana_bienvenida.mainloop()