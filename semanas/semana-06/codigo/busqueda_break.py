# Búsqueda anticipada de un valor (0) entre N números — Forma directa con break
VALOR_BUSCADO = 0
encontrado = False
i = 0

N = int(input("Ingrese la cantidad de números: "))

while i < N:
    i += 1
    num = int(input(f"Ingrese el número {i}: "))
    if num == VALOR_BUSCADO:
        encontrado = True
        break

if encontrado:
    print(f"{VALOR_BUSCADO} encontrado en la posición {i}")
else:
    print(f"{VALOR_BUSCADO} no encontrado")
