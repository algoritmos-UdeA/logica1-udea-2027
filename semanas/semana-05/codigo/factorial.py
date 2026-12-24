# Cálculo del factorial de un número entero no negativo n (n >= 0)
i = 1     # Contador (variable de control)
fact = 1  # Acumulador de producto

n = int(input("Digite un número entero mayor o igual a 0: "))

while i <= n:
    fact = fact * i
    i = i + 1

print(f"{n}! = {fact}")
