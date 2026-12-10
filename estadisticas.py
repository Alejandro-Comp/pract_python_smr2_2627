notas = [5.25, 6, 7, 2.25, 8.33, 9, 10, 1.33]

# min, max, sum, len --> Mostrar, notas mas alta, mas baja, nota media.
# all, any --> mostrar si hay algun suspenso, si no hay ningun cero.

print("¿Cuantas notas hay? -->", len(notas))
print("Nota mas alta: ", max(notas))
print("Nota mas baja: ", min(notas))
print("Nota media: ", sum(notas)/len(notas))
print("Hay suspensos? ", any(notas)<5)
print("Hay algun cero?", all(nostas)==0)