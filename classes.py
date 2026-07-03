class Personaje:
    def __init__(self, nombre, fuerza, inteligencia, defensa, vida):
        self.nombre = nombre
        self.fuerza = fuerza
        self.inteligencia = inteligencia
        self.defensa = defensa
        self.vida = vida
    
    def atributos(self):
        print(f"{self.nombre}:")
        print(f"-Fuerza: {self.fuerza}")
        print(f"-Inteligencia: {self.inteligencia}")
        print(f"-Defensa: {self.defensa}")
        print(f"-Vida: {self.vida}")
    
    def subir_nivel(self, fuerza, inteligencia, defensa):
        self.fuerza += fuerza
        self.inteligencia += inteligencia
        self.defensa += defensa
        
    def esta_vivo(self):
        return self.vida > 0
    
    def morir(self):
        self.vida = 0
        print(f"{self.nombre} ha muerto")
        
    def daño(self, enemigo):
        return self.fuerza - enemigo.defensa
    
    def atacar(self, enemigo):
        daño = self.daño(enemigo)
        enemigo.vida -= daño
        print(f"{self.nombre} ha realizado {daño} puntos de daño a {enemigo.nombre}")
        if enemigo.esta_vivo():
            print(f"La vida de {enemigo.nombre} es {enemigo.vida}")
        else:
            enemigo.morir()
            
            
mi_personaje = Personaje("Oscar", 10, 15, 5, 100)
mi_enemigo = Personaje("Racso", 8, 15, 3, 7)

# Guerrero
class Guerrero(Personaje):
    def __init__(self, nombre, fuerza, inteligencia, defensa, vida, espada):
        super().__init__(nombre, fuerza, inteligencia, defensa, vida)
        self.espada = espada
    
    def cambiar_arma(self):
        opcion = int(input("Elige un arma: (1) Acero Valytio, daño 8. (2) Matadragones, daño 10 -> "))
        if opcion == 1:
            self.espada = 8
        elif opcion == 2:
            self.espada = 10
        else:
            print("Número de arma incorrecto")
    
    def atributos(self):
        super().atributos()
        print(f"-Espada: {self.espada}")
        
    def daño(self, enemigo):
        return self.fuerza*self.espada - enemigo.defensa
        
# Mago
class Mago(Personaje):
    def __init__(self, nombre, fuerza, inteligencia, defensa, vida, libro):
        super().__init__(nombre, fuerza, inteligencia, defensa, vida)
        self.libro = libro
    
    def atributos(self):
        super().atributos()
        print(f"-Libro: {self.libro}")
        
    def daño(self, enemigo):
        return self.inteligencia*self.libro - enemigo.defensa
    
personaje_1 = Personaje("Guts", 20, 15, 10, 100)
personaje_2 = Mago("Vanessa", 20, 15, 10, 100, 5)

print(f"Atributos iniciales de {personaje_1.nombre}:")
personaje_1.atributos()
print(f"Atributos iniciales de {personaje_2.nombre}:")
personaje_2.atributos()
    
def combate(jugador_1, jugador_2):
    turno = 1
    while jugador_1.esta_vivo() and jugador_2.esta_vivo():
        print(f"\nTurno {turno}")
        print(f">>> Acción de: {jugador_1.nombre}")
        jugador_1.atacar(jugador_2)
        print(f">>> Acción de: {jugador_1.nombre}")
        jugador_2.atacar(jugador_1)
        turno += 1
    if jugador_1.esta_vivo():
        print(f"{jugador_1.nombre} ha ganado!")
    elif jugador_2.esta_vivo():
        print(f"{jugador_2.nombre} ha ganado!")
    else:
        print("Empate!")
        
combate(personaje_1, personaje_2)
