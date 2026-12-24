# Conversión modular de temperaturas (Celsius <-> Fahrenheit) con pruebas assert

def celsius_a_fahrenheit(c):
    return (9 / 5) * c + 32


def fahrenheit_a_celsius(f):
    return (f - 32) * 5 / 9


# ---------- Pruebas unitarias ----------
assert celsius_a_fahrenheit(0) == 32.0
assert celsius_a_fahrenheit(100) == 212.0
assert round(celsius_a_fahrenheit(-40), 2) == -40.0
assert round(fahrenheit_a_celsius(32), 2) == 0.0
assert round(fahrenheit_a_celsius(212), 2) == 100.0


# ---------- Programa principal ----------
temp_c = float(input("Digite la temperatura en grados Celsius: "))
temp_f = celsius_a_fahrenheit(temp_c)
print(f"{temp_c:.1f} °C = {temp_f:.1f} °F")
