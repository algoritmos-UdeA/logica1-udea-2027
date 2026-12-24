# Notas de un curso (iteraciones desconocidas) — Control con BANDERA
# Versión corregida: valida cada grupo antes de dividir para evitar ZeroDivisionError
NOTA_MINIMA = 3.0
notas_aprobadas = 0
notas_reprobadas = 0
suma_aprobadas = 0.0
suma_reprobadas = 0.0

hay_estudiante = input("¿Hay estudiante para registrar? (s/n): ")

while hay_estudiante == "s" or hay_estudiante == "S":
    nota = float(input("Digite la nota (0.0 a 5.0): "))
    if nota >= NOTA_MINIMA:
        notas_aprobadas += 1
        suma_aprobadas += nota
    else:
        notas_reprobadas += 1
        suma_reprobadas += nota
    hay_estudiante = input("¿Hay otro estudiante? (s/n): ")

num_notas = notas_aprobadas + notas_reprobadas
suma_notas = suma_aprobadas + suma_reprobadas

if num_notas == 0:
    print("No se ingresaron estudiantes.")
else:
    p_aprobaron = (notas_aprobadas / num_notas) * 100
    p_reprobaron = (notas_reprobadas / num_notas) * 100
    prom_general = suma_notas / num_notas
    print(f"Aprobaron: {p_aprobaron:.2f}% | Reprobaron: {p_reprobaron:.2f}%")
    print(f"Promedio general: {prom_general:.2f}")
    if notas_aprobadas > 0:
        print(f"Promedio aprobadas: {suma_aprobadas / notas_aprobadas:.2f}")
    else:
        print("No hubo notas aprobadas.")
    if notas_reprobadas > 0:
        print(f"Promedio reprobadas: {suma_reprobadas / notas_reprobadas:.2f}")
    else:
        print("No hubo notas reprobadas.")
