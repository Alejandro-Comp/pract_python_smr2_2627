

agenda = {}

while True:
    print("\n1. Añadir")
    print("2. Buscar")
    print("3. Borrar")
    print("4. Listar")
    print("5. Salir")

    opcion = input("Elige una opción: ")

    if opcion == "1":
        nombre = input("Nombre: ")
        telefono = input("Telefono: ")
        agenda[nombre] = telefono

    elif opcion == "2":
        nombre = input("Nombre: ")
        if nombre in agenda:
            print(agenda[nombre])
        else:
            print("No existe")

    elif opcion == "3":
        nombre = input("Nombre: ")
        if nombre in agenda:
            del agenda[nombre]
            print("Borrado")
        else:
            print("No existe")

    elif opcion == "4":
        print(agenda)

    elif opcion == "5":
        break

alumnos = {
    "Ana": 8,
    "Luis": 4,
    "Marta": 9,
    "Pedro": 3
}

media = sum(alumnos.values()) / len(alumnos)
print("Nota media:", media)

mejor = max(alumnos, key=alumnos.get)
print("Mejor alumno:", mejor)

print("Suspendidos:")
for nombre in alumnos:
    if alumnos[nombre] < 5:
        print(nombre)
