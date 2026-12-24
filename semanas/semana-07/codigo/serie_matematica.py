# Suma de los primeros N términos de la serie s = 1 + 2x + 3x^2 + ... + N*x^(N-1)
s = 0.0
coef = 1

N = int(input("Digite la cantidad de términos N: "))
x = float(input("Digite el valor real de x: "))

for i in range(N):
    term = coef * (x ** i)
    print(f"i = {i}; x**i = {x ** i:.4f}, coef = {coef}, term = {term:.4f}")
    s += term
    coef += 1

print(f"s = {s:.4f}")
