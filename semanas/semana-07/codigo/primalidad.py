# Verificación de primalidad usando bandera booleana y ruptura anticipada (break)
num = int(input("Ingrese un número entero: "))

if num < 2:
    es_primo = False
else:
    es_primo = True
    for i in range(2, num // 2 + 1):
        if num % i == 0:
            es_primo = False
            break

if es_primo:
    print(f"{num} es primo")
else:
    print(f"{num} no es primo")
