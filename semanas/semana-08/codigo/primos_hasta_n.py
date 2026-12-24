# Cantidad de números primos entre 2 y num_sup (inclusive) — for dentro de for con break
num_sup = int(input("Indique el límite superior: "))
cant_primos = 0

for i in range(2, num_sup + 1):
    es_primo = True
    for j in range(2, i // 2 + 1):
        if i % j == 0:
            es_primo = False
            break
    if es_primo:
        print(i, end=" ")
        cant_primos += 1

print()
print(f"Cantidad de primos hasta {num_sup}: {cant_primos}")
