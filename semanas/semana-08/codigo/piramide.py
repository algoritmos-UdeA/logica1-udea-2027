# Pirámide centrada de asteriscos de N filas (dos ciclos internos consecutivos)
N = int(input("Ingrese el número de filas: "))
num_espacios = N - 1
num_asteriscos = 1

for i in range(1, N + 1):
    for j in range(num_espacios):
        print(" ", end="")
    num_espacios -= 1

    for j in range(num_asteriscos):
        print("*", end="")
    num_asteriscos += 2

    print()
