# Primeros N números primos — for interno dentro de un while externo
N = int(input("Indique cuántos números primos desea ver: "))
primos_encontrados = 0
num = 2

while primos_encontrados < N:
    es_primo = True
    for j in range(2, num // 2 + 1):
        if num % j == 0:
            es_primo = False
            break
    if es_primo:
        print(num, end=" ")
        primos_encontrados += 1
    num += 1
print()
