# Suma de los primeros N números enteros positivos usando ciclo while
num = 1   # Contador (variable de control)
suma = 0  # Acumulador

N = int(input("Ingrese la cantidad de números a sumar: "))

while num <= N:
    suma = suma + num
    num = num + 1

print(f"La suma de los {N} primeros números es {suma}")
