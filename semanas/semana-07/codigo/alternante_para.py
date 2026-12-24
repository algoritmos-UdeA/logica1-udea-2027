# Secuencia descendente de n a 1 con signo alternante usando for y range descendente
n = int(input("Ingrese un número entero positivo: "))
i = 0

for num in range(n, 0, -1):
    print(((-1) ** i) * num, end=" ")
    i += 1
print()
