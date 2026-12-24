# Validación de entrada con while True + break (edad en el rango [0, 120])
while True:
    edad = int(input("Ingrese su edad (0 a 120): "))
    if 0 <= edad <= 120:
        break
    else:
        print("Edad inválida, intente de nuevo.")

print(f"Edad registrada: {edad}")
