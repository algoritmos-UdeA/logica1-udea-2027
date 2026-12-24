# Demostración de los cuatro tipos de funciones y siete formas de invocación
PI = 3.1416


def celsius_a_fahrenheit(c):
    return (9 / 5) * c + 32


def fahrenheit_a_celsius(f):
    return (f - 32) * 5 / 9


def calcular_area_circulo(radio):
    return PI * (radio ** 2)


def calcular_area_rectangulo(base, altura):
    return base * altura


def mostrar_menu():
    print("--- Áreas y conversiones ---")


def mostrar_area(figura, area):
    print(f"Área del {figura}: {area:.2f}")


# Siete formas de invocar funciones
mostrar_menu()                                               # 1. Sin argumentos ni retorno
temp_f = celsius_a_fahrenheit(25)                            # 2. Guardando el valor retornado (77.0)
print(f"100 °C = {celsius_a_fahrenheit(100):.1f} °F")        # 3. Directamente dentro de print()
temp_c = fahrenheit_a_celsius(temp_f)                        # 4. Pasando una variable como argumento (25.0)
print(f"{temp_f:.1f} °F = {temp_c:.1f} °C")
area = calcular_area_circulo(5)                              # 5. Un argumento con retorno (78.54)
mostrar_area("círculo", area)                                # 6. Dos argumentos sin retorno
mostrar_area("rectángulo", calcular_area_rectangulo(4, 3))   # 7. Llamada anidada como argumento
