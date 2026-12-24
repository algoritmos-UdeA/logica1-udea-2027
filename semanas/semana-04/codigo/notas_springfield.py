# -*- coding: utf-8 -*-
"""
Programa: Notas de Springfield (if / elif / else con validación de rango)
Descripción: Convierte una calificación numérica en [0, 100] a su letra
             equivalente (A, B, C, D o E).
"""

# Constantes
NOTA_MINIMA = 0
NOTA_MAXIMA = 100

# Entrada
nota_num = int(input(f"Digite la nota [{NOTA_MINIMA}, {NOTA_MAXIMA}]: "))

# Proceso y salida
if (nota_num < NOTA_MINIMA) or (nota_num > NOTA_MAXIMA):
    print("ERROR: Nota inválida, fuera de rango [0, 100].")
else:
    if nota_num >= 90:
        nota_letra = "A"
    elif nota_num >= 80:
        nota_letra = "B"
    elif nota_num >= 70:
        nota_letra = "C"
    elif nota_num >= 60:
        nota_letra = "D"
    else:
        nota_letra = "E"
    print(f"Calificación {nota_num} -> Letra: {nota_letra}")
