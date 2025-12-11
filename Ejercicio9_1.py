class CuerpoNatural:
    def __init__(self, nombre, tipo, sistema, masa, x, y, vx, vy):
        self.nombre = nombre
        self.tipo = tipo
        self.sistema = sistema
        self.masa = masa
        self.x = x
        self.y = y
        self.vx = vx
        self.vy = vy

    def avanzar(self):
        self.x += self.vx
        self.y += self.vy

    def __str__(self):
        return f"{self.nombre} ({self.tipo}) Pos({self.x},{self.y}) Vel({self.vx},{self.vy})"


class Planeta(CuerpoNatural):
    def __init__(self, nombre, sistema, masa, x, y, vx, vy, radio, max_satelites, atmosfera):
        super().__init__(nombre, "Planeta", sistema, masa, x, y, vx, vy)
        self.radio = radio
        self.max_satelites = max_satelites
        self.atmosfera = atmosfera


class SateliteNatural(CuerpoNatural):
    def __init__(self, nombre, sistema, masa, x, y, vx, vy, cuerpo_orbita, distancia):
        super().__init__(nombre, "SateliteNatural", sistema, masa, x, y, vx, vy)
        self.cuerpo_orbita = cuerpo_orbita
        self.distancia = distancia


class Cometa(CuerpoNatural):
    def __init__(self, nombre, sistema, masa, x, y, vx, vy, periodo, cola_visible):
        super().__init__(nombre, "Cometa", sistema, masa, x, y, vx, vy)
        self.periodo = periodo
        self.cola_visible = cola_visible


class Propulsion:
    def __init__(self, tipo, cantidad, empuje_max):
        self.tipo = tipo
        self.cantidad = cantidad
        self.empuje_max = empuje_max

    def consumir(self, cantidad):
        self.cantidad = max(0, self.cantidad - cantidad)

    def queda(self):
        return self.cantidad > 0


class Comunicaciones:
    def __init__(self, potencia, frecuencias, operativo):
        self.potencia = potencia
        self.frecuencias = frecuencias
        self.operativo = operativo

    def enviar(self, msg):
        if self.operativo:
            print("Transmitiendo:", msg)


class EstructuraEspacial:
    def __init__(self, nombre, agencia, pais, x, y, vx, vy, estado, propulsion, comunicaciones):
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
        self.centro = None

    def asignar_centro(self, centro):
        self.centro = centro

    def avanzar(self):
        self.x += self.vx
        self.y += self.vy

    def __str__(self):
        return f"{self.nombre} ({self.estado}) Pos({self.x},{self.y})"


class SateliteArtificial(EstructuraEspacial):
    def __init__(self, nombre, agencia, pais, x, y, vx, vy, estado, propulsion, comunicaciones, cuerpo_orbita, altura, funcion):
        super().__init__(nombre, agencia, pais, x, y, vx, vy, estado, propulsion, comunicaciones)
        self.cuerpo_orbita = cuerpo_orbita
        self.altura = altura
        self.funcion = funcion


class Cohete(EstructuraEspacial):
    def __init__(self, nombre, agencia, pais, x, y, vx, vy, estado, propulsion, comunicaciones, empuje_total, capacidad, lanzamientos):
        super().__init__(nombre, agencia, pais, x, y, vx, vy, estado, propulsion, comunicaciones)
        self.empuje_total = empuje_total
        self.capacidad = capacidad
        self.lanzamientos = lanzamientos

    def lanzar(self):
        self.lanzamientos += 1


class SistemaPlanetario:
    def __init__(self, nombre, estrella):
        self.nombre = nombre
        self.estrella = estrella
        self.objetos = []

    def agregar(self, obj):
        self.objetos.append(obj)


class Constelacion:
    def __init__(self, nombre, tipo_orbita):
        self.nombre = nombre
        self.tipo_orbita = tipo_orbita
        self.estructuras = []

    def agregar(self, est):
        self.estructuras.append(est)


class CentroControl:
    def __init__(self, nombre, pais, operadores):
        self.nombre = nombre
        self.pais = pais
        self.operadores = operadores
        self.estructuras = []

    def asignar(self, est):
        self.estructuras.append(est)
        est.asignar_centro(self)

    def enviar_orden(self, est, orden):
        if est in self.estructuras:
            print("Orden enviada a", est.nombre, ":", orden)


sol = SistemaPlanetario("Sistema Solar", "Sol")
tierra = Planeta("Tierra", "Sistema Solar", 1, 0, 0, 1, 0, 6371, 1, True)
luna = SateliteNatural("Luna", "Sistema Solar", 0.012, 1, 0, 1, 1, "Tierra", 384400)
halley = Cometa("Halley", "Sistema Solar", 0.0001, -3, 4, 0, -1, 75, True)
sol.agregar(tierra)
sol.agregar(luna)
sol.agregar(halley)

p1 = Propulsion("Quimico", 100, 500)
c1 = Comunicaciones(50, [2.4, 8.1], True)
p2 = Propulsion("Ionico", 70, 200)
c2 = Comunicaciones(30, [1.4, 7.2], True)

sat1 = SateliteArtificial("SatCom1", "ESA", "EU", 5, 5, 0, 1, "En lanzamiento", p1, c1, "Tierra", 500, "Comunicacion")
cohete = Cohete("Falcon9", "NASA", "USA", 10, 10, 0, 2, "Listo", p2, c2, 7600, 22800, 0)

const = Constelacion("Observación Polar", "LEO")
const.agregar(sat1)

cc = CentroControl("Control Houston", "USA", 25)
cc.asignar(sat1)
cc.asignar(cohete)

print("ESTADO INICIAL")
print(tierra)
print(luna)
print(halley)
print(sat1)
print(cohete)
print("Combustible cohete:", cohete.propulsion.cantidad)

tierra.avanzar()
sat1.estado = "En órbita"
cohete.propulsion.consumir(20)
cohete.lanzar()

print("\nESTADO FINAL")
print(tierra)
print(sat1)
print("Combustible cohete:", cohete.propulsion.cantidad)
print("Lanzamientos:", cohete.lanzamientos)
