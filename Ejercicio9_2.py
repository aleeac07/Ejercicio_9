import tkinter as tk
import random
import math

class CuerpoNatural:
    def __init__(self, nombre, tipo, sistema, masa, x, y, vx, vy, radio):
        self.nombre = nombre
        self.tipo = tipo
        self.sistema = sistema
        self.masa = masa
        self.x = x
        self.y = y
        self.vx = vx
        self.vy = vy
        self.radio = radio

    def avanzar(self):
        self.x += self.vx
        self.y += self.vy


class Propulsion:
    def __init__(self, tipo, cantidad, empuje):
        self.tipo = tipo
        self.cantidad = cantidad
        self.empuje = empuje

    def consumir(self, n):
        self.cantidad = max(0, self.cantidad - n)

    def queda(self):
        return self.cantidad > 0


class Comunicaciones:
    def __init__(self, potencia, frecuencias, operativo):
        self.potencia = potencia
        self.frecuencias = frecuencias
        self.operativo = operativo

    def enviar(self, msg):
        if self.operativo:
            print(msg)


class EstructuraEspacial:
    def __init__(self, nombre, agencia, pais, x, y, vx, vy, estado, propulsion, comunicaciones, tam=15):
        self.nombre = nombre
        self.agencia = agencia
        self.pais = pais
        self.x = x
        self.y = y
        self.vx = vx
        self.vy = vy
        self.estado = estado
        self.propulsion = propulsion
        self.comunicaciones = comunicaciones
        self.tam = tam

    def avanzar(self):
        self.x += self.vx
        self.y += self.vy


class VistaSimulador:
    def __init__(self, naturales, estructuras):
        self.naturales = naturales
        self.estructuras = estructuras
        self.root = tk.Tk()
        self.root.title("Simulador Espacial")
        self.canvas = tk.Canvas(self.root, width=900, height=600, bg="black")
        self.canvas.pack(side="left", fill="both", expand=True)
        self.panel = tk.Frame(self.root, width=200, bg="gray15")
        self.panel.pack(side="right", fill="y")
        self.info = tk.Label(self.panel, text="", fg="white", bg="gray15", font=("Arial", 12))
        self.info.pack(pady=20)
        self.btn1 = tk.Button(self.panel, text="Avanzar", command=self.avanzar)
        self.btn1.pack(pady=10)
        self.btn2 = tk.Button(self.panel, text="Animación", command=self.animar)
        self.btn2.pack(pady=10)
        self.animando = False
        self.dibujos = {}
        self.estrellas = []
        self.generar_estrellas()
        self.canvas.bind("<Button-1>", self.seleccionar)
        self.dibujar()
        self.root.mainloop()

    def generar_estrellas(self):
        for _ in range(120):
            x = random.randint(0, 900)
            y = random.randint(0, 600)
            s = random.randint(1, 2)
            self.estrellas.append((x, y, s))

    def dibujar_fondo(self):
        for x, y, s in self.estrellas:
            self.canvas.create_oval(x, y, x+s, y+s, fill="white")

    def dibujar_planeta(self, n):
        r = n.radio
        return self.canvas.create_oval(n.x-r, n.y-r, n.x+r, n.y+r, fill="orange")

    def dibujar_nave(self, e):
        t = e.tam
        p1 = (e.x, e.y - t)
        p2 = (e.x - t, e.y + t)
        p3 = (e.x + t, e.y + t)
        return self.canvas.create_polygon(p1, p2, p3, fill="cyan")

    def dibujar(self):
        self.canvas.delete("all")
        self.dibujar_fondo()
        for n in self.naturales:
            d = self.dibujar_planeta(n)
            self.dibujos[d] = n
        for e in self.estructuras:
            d = self.dibujar_nave(e)
            self.dibujos[d] = e

    def avanzar(self):
        for n in self.naturales:
            n.avanzar()
        for e in self.estructuras:
            e.avanzar()
        self.dibujar()

    def animar(self):
        self.animando = not self.animando
        if self.animando:
            self.actualizar_animacion()

    def actualizar_animacion(self):
        if self.animando:
            self.avanzar()
            self.root.after(50, self.actualizar_animacion)

    def seleccionar(self, ev):
        obj = self.canvas.find_closest(ev.x, ev.y)[0]
        o = self.dibujos[obj]
        self.info.config(text=f"{o.nombre}\nPos({int(o.x)}, {int(o.y)})\nVel({o.vx}, {o.vy})")


if __name__ == "__main__":
    tierra = CuerpoNatural("Tierra", "Planeta", "SS", 1, 300, 300, 0, 0, 40)
    luna = CuerpoNatural("Luna", "Satelite", "SS", 1, 450, 300, 0, 1, 15)
    p = Propulsion("Ionico", 100, 200)
    c = Comunicaciones(50, [2.4], True)
    sat = EstructuraEspacial("Nave1", "ESA", "EU", 200, 150, 2, 1, "En órbita", p, c, tam=12)
    nave2 = EstructuraEspacial("Nave2", "NASA", "USA", 600, 450, -1, -2, "En misión", p, c, tam=18)

    VistaSimulador([tierra, luna], [sat, nave2])
