# Primeros N términos de la sucesión de Fibonacci (0, 1, 1, 2, 3, 5, ...)
n0 = 0
n1 = 1

N = int(input("Ingrese la cantidad de términos (entero positivo): "))

if N <= 0:
    print("Error: el número de términos debe ser positivo.")
elif N == 1:
    print(n0)
else:
    print(n0, end=" ")
    print(n1, end=" ")
    for i in range(3, N + 1):
        n2 = n0 + n1
        print(n2, end=" ")
        n0 = n1
        n1 = n2
    print()
