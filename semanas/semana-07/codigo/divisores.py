# Divisores positivos de un número entero positivo (optimizado hasta num // 2 + num)
num = int(input("Ingrese un número entero positivo: "))

if num <= 0:
    print("Debe ingresar un entero positivo.")
else:
    num_divisores = 0
    for i in range(1, num // 2 + 1):
        if num % i == 0:
            num_divisores += 1
            print(f"{i} es divisor de {num}")
    # Todo entero positivo es divisor de sí mismo
    num_divisores += 1
    print(f"{num} es divisor de {num}")
    print(f"Total de divisores de {num}: {num_divisores}")
