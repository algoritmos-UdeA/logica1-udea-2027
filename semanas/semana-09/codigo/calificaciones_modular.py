# Estadísticas de calificaciones con diseño modular y pruebas assert
NOTA_MINIMA = 3.0


def es_nota_aprobatoria(nota, nota_minima):
    return nota >= nota_minima


def calcular_promedio(suma, cantidad):
    if cantidad == 0:
        return 0.0
    return suma / cantidad


def imprimir_reporte(est_aprob, est_reprob, suma_aprob, suma_reprob):
    total = est_aprob + est_reprob
    prom_aprob = calcular_promedio(suma_aprob, est_aprob)
    prom_reprob = calcular_promedio(suma_reprob, est_reprob)
    prom_curso = calcular_promedio(suma_aprob + suma_reprob, total)

    print(f"Aprobaron: {est_aprob} ({(est_aprob / total) * 100:.1f} %)")
    print(f"Reprobaron: {est_reprob} ({(est_reprob / total) * 100:.1f} %)")
    print(f"Promedio aprobadas: {prom_aprob:.2f}")
    print(f"Promedio reprobadas: {prom_reprob:.2f}")
    print(f"Promedio general: {prom_curso:.2f}")


# ---------- Pruebas unitarias ----------
assert es_nota_aprobatoria(3.0, 3.0) is True
assert es_nota_aprobatoria(2.9, 3.0) is False
assert round(calcular_promedio(11.8, 3), 2) == 3.93
assert calcular_promedio(0.0, 0) == 0.0


# ---------- Programa principal ----------
notas_aprobadas = 0
notas_reprobadas = 0
suma_aprobadas = 0.0
suma_reprobadas = 0.0

N = int(input("Ingrese el número de estudiantes: "))
for i in range(N):
    nota = float(input(f"Ingrese la nota del estudiante {i + 1}: "))
    if es_nota_aprobatoria(nota, NOTA_MINIMA):
        notas_aprobadas += 1
        suma_aprobadas += nota
    else:
        notas_reprobadas += 1
        suma_reprobadas += nota

if N <= 0:
    print("No hay estudiantes.")
else:
    imprimir_reporte(notas_aprobadas, notas_reprobadas, suma_aprobadas, suma_reprobadas)
