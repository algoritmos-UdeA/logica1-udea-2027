# Cuadrado hueco de asteriscos de N x N
N = int(input("Ingrese el lado del cuadrado (entero positivo): "))

for i in range(N):
    if i == 0 or i == N - 1:
        for j in range(N):
            print("*", end="")
    else:
        print("*", end="")
        for j in range(1, N - 1):
            print(" ", end="")
        print("*", end="")
    print()
