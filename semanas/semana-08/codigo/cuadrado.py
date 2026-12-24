# Cuadrado sólido de asteriscos de N x N usando ciclos for anidados
N = int(input("Ingrese el lado del cuadrado (entero positivo): "))

for i in range(N):
    for j in range(N):
        print("*", end="")
    print()
