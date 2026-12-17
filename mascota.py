
import random

class Mascota:

    def __init__(self, nombre):
        self.nombre = nombre
        self.energia = 50
        self.hambre = 50

    def comer(self):
        cantidad = random.randint(10, 25)
        self.hambre -= cantidad

        if self.hambre < 0:
            self.hambre = 0

        print(f"{self.nombre} ha comido {cantidad} puntos de hambre.")
        self.maullar()

    def jugar(self):
        if self.energia >= 20:
            self.energia -= 20
            self.hambre += 15

            if self.hambre > 100:
                self.hambre = 100

            print(f"{self.nombre} ha jugado y se ha divertido.")
            self.ladrar()
        else:
            print(f"{self.nombre} está demasiado cansada para jugar.")

    def ladrar(self):
        print(f"{self.nombre}: ¡Guau, guau!")

    def maullar(self):
        print(f"{self.nombre}: ¡Miau, miau!")

    def dormir(self):
        self.energia += 20

        if self.energia > 100:
            self.energia = 100

        print(f"{self.nombre} está durmiendo.")
        print(f"{self.nombre} ha recuperado energía.")

    def estado(self):
        print(f"\n--- Estado de {self.nombre} ---")
        print(f"Energía: {self.energia}")
        print(f"Hambre: {self.hambre}")


nombre = input("Introduce el nombre de tu mascota: ")

mi_mascota = Mascota(nombre)

while True:

    print("\n--- MENÚ DE MASCOTA ---")
    print("1. Comer")
    print("2. Jugar")
    print("3. Ver estado")
    print("4. Dormir")
    print("5. Salir")

    opcion = input("Elige una opción: ")

    if opcion == "1":
        mi_mascota.comer()

    elif opcion == "2":
        mi_mascota.jugar()

    elif opcion == "3":
        mi_mascota.estado()

    elif opcion == "4":
        mi_mascota.dormir()

    elif opcion == "5":
        print("¡Hasta pronto!")
        break

    else:
        print("Opción no válida. Inténtalo de nuevo.")
