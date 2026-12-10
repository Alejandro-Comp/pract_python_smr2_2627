numeros = []

cantidad = int(input("¿Cuántos números quieres introducir? "))

for i in range(cantidad):
    num = int(input("Introduce un número: "))
    numeros.append(num)

print("Lista original:", numeros)

menor_mayor = sorted(numeros)
print("De menor a mayor:", menor_mayor)

mayor_menor = sorted(numeros, reverse=True)
print("De mayor a menor:", mayor_menor)


#-----------------------------------------------------------------------------

pares = []
impares = []

for num in numeros:
    if num % 2 == 0:
        pares.append(num)
    else:
        impares.append(num)

print("\nNúmeros pares:", pares)
print("Números impares:", impares)

#-----------------------------------------------------------------------------

buscar = int(input("\n¿Qué número quieres buscar? "))

contador = 0
posiciones = []

for i in range(len(numeros)):
    if numeros[i] == buscar:
        contador += 1
        posiciones.append(i)

print("\nEl número aparece", contador, "veces")
print("Aparece en los índices:", posiciones)