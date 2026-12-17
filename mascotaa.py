
import random

# Definición de la clase Mascota
class Mascota:

    # Método constructor
    def __init__(self, nombre):
        self.nombre = nombre
        self.energia = 50
        self.hambre = 50

    # Método para comer
    def comer(self):
        cantidad = random.randint(10, 25)
        self.hambre -= cantidad

        if self.hambre < 0:
            self.hambre = 0

        print(f"{self.nombre} ha comido y ha reducido su hambre en {cantidad} puntos.")

    # Método para jugar
    def jugar(self):
        if self.energia >= 20:
            self.energia -= 20
            self.hambre += 15

            if self.hambre > 100:
                self.hambre = 100

            print(f"{self.nombre} ha jugado. ")
        else:
            print(f"{self.nombre} está muy cansada.")

    # Método para mostrar el estado
    def estado(self):
        print("\n ESTADO DE LA MASCOTA ")
        print(f"Nombre: {self.nombre}")
        print(f"Energía: {self.energia}")
        print(f"Hambre: {self.hambre}")


# PROGRAMA PRINCIPAL

nombre = input("Introduce el nombre de tu mascota: ")

mi_mascota = Mascota(nombre)

while True:
    print("\nMENÚ DE MASCOTA ")
    print("1. Comer")
    print("2. Jugar")
    print("3. Ver estado")
    print("4. Salir")

    opcion = input("Elige una opción: ")

    if opcion == "1":
        mi_mascota.comer()

    elif opcion == "2":
        mi_mascota.jugar()

    elif opcion == "3":
        mi_mascota.estado()

    elif opcion == "4":
        print(f"¡Hasta pronto! Cuida de {mi_mascota.nombre}.")
        break

    else:
        print("Opción no válida. Inténtalo de nuevo.")
