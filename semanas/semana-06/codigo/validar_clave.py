# Validación de clave con máximo 3 intentos (combina condición del while y break)
CLAVE_REAL = "1234"
MAX_INTENTOS = 3
intentos = 0
correcta = False

while intentos < MAX_INTENTOS:
    clave = input("Ingrese su clave: ")
    if clave == CLAVE_REAL:
        correcta = True
        break
    intentos += 1
    print(f"Clave incorrecta (intento {intentos} de {MAX_INTENTOS}).")

if correcta:
    print("Acceso concedido.")
else:
    print("Acceso bloqueado.")
