# Secuencia descendente de n a 1 con signo alternante (ej. 6 -5 4 -3 2 -1)
# Forma A: usando una bandera booleana alternada con not
n = int(input("Ingrese un número entero positivo: "))

print("Forma A (bandera booleana):", end=" ")
flag_negativo = False
num = n
while num > 0:
    if flag_negativo:
        print(-num, end=" ")
    else:
        print(num, end=" ")
    flag_negativo = not flag_negativo
    num = num - 1
print()

# Forma B: usando la fórmula cerrada (-1) ** i
print("Forma B (fórmula (-1)**i):", end=" ")
i = 0
num = n
while num > 0:
    print(((-1) ** i) * num, end=" ")
    i = i + 1
    num = num - 1
print()
