# Aproximación de e^x mediante serie de Taylor (N + 1 términos, n = 0..N)
suma = 0.0

N = int(input("Indique el valor de N (exponente del último término): "))
x = float(input("Indique el valor real de x: "))

for n in range(0, N + 1):
    fact = 1
    for j in range(1, n + 1):
        fact *= j
    term = (x ** n) / fact
    suma += term

print(f"e^{x} aproximado con N = {N} es: {suma:.6f}")
