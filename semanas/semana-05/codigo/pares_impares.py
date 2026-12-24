# Conteo y promedio de N números pares e impares (con validación de división por cero)
cant_pares = 0
cant_impares = 0
sum_pares = 0
sum_impares = 0
i = 0

N = int(input("Digite la cantidad de números a ingresar: "))

while i < N:
    num = int(input(f"Ingrese el número {i + 1}: "))
    if num % 2 == 0:
        cant_pares += 1
        sum_pares += num
    else:
        cant_impares += 1
        sum_impares += num
    i += 1

if (cant_impares == 0) and (cant_pares == 0):
    print("No se ingresaron números.")
elif cant_pares == 0:
    print("No se ingresaron números pares.")
    prom_impares = sum_impares / cant_impares
    print(f"Impares: {cant_impares} | Promedio: {prom_impares:.2f}")
elif cant_impares == 0:
    print("No se ingresaron números impares.")
    prom_pares = sum_pares / cant_pares
    print(f"Pares: {cant_pares} | Promedio: {prom_pares:.2f}")
else:
    prom_pares = sum_pares / cant_pares
    prom_impares = sum_impares / cant_impares
    print(f"Pares: {cant_pares} | Promedio: {prom_pares:.2f}")
    print(f"Impares: {cant_impares} | Promedio: {prom_impares:.2f}")
