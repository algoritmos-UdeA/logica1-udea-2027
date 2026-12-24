# Estadísticas de notas con validación de rango (continue) y búsqueda de extremos
NOTA_MINIMA = 3.0
MINIMO_VALIDO = 0.0
MAXIMO_VALIDO = 5.0

notas_aprobadas = 0
notas_reprobadas = 0
suma_aprobadas = 0.0
suma_reprobadas = 0.0
notas_validas = 0

N = int(input("Ingrese el número de estudiantes: "))

for i in range(N):
    nota = float(input(f"Ingrese la nota del estudiante {i + 1}: "))

    # Descartar notas fuera del rango [0.0, 5.0] sin terminar el ciclo
    if nota < MINIMO_VALIDO or nota > MAXIMO_VALIDO:
        print(f"Error: la nota {nota} está fuera de rango; se descarta.")
        continue

    # Inicialización de extremos con el primer dato válido
    if notas_validas == 0:
        nota_maxima = nota
        nota_minima = nota
    else:
        if nota > nota_maxima:
            nota_maxima = nota
        if nota < nota_minima:
            nota_minima = nota
    notas_validas += 1

    if nota >= NOTA_MINIMA:
        notas_aprobadas += 1
        suma_aprobadas += nota
    else:
        notas_reprobadas += 1
        suma_reprobadas += nota

if notas_validas == 0:
    print("No se registraron notas válidas.")
else:
    suma_notas = suma_aprobadas + suma_reprobadas
    p_aprobaron = (notas_aprobadas / notas_validas) * 100
    p_reprobaron = (notas_reprobadas / notas_validas) * 100
    print(f"Notas válidas: {notas_validas}")
    print(f"Aprobaron: {p_aprobaron:.2f}% | Reprobaron: {p_reprobaron:.2f}%")
    print(f"Promedio general: {suma_notas / notas_validas:.2f}")
    if notas_aprobadas > 0:
        print(f"Promedio aprobadas: {suma_aprobadas / notas_aprobadas:.2f}")
    if notas_reprobadas > 0:
        print(f"Promedio reprobadas: {suma_reprobadas / notas_reprobadas:.2f}")
    print(f"Nota mínima: {nota_minima:.2f} | Nota máxima: {nota_maxima:.2f}")
