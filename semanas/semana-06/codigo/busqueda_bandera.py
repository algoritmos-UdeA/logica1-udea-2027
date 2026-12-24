# Búsqueda anticipada de un valor (0) entre N números — Forma estructurada con BANDERA
VALOR_BUSCADO = 0
encontrado = False
i = 0

N = int(input("Ingrese la cantidad de números: "))

while (i < N) and (not encontrado):
    i += 1
    num = int(input(f"Ingrese el número {i}: "))
    if num == VALOR_BUSCADO:
        encontrado = True

if encontrado:
    print(f"{VALOR_BUSCADO} encontrado en la posición {i}")
else:
    print(f"{VALOR_BUSCADO} no encontrado")
