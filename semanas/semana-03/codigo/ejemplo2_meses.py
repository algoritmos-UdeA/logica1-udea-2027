# -*- coding: utf-8 -*-
"""
Programa: Cálculo del número de meses entre dos años
Descripción: Solicita el año inicial y el año final (suponiendo final >= inicial)
             y muestra el número total de meses transcurridos entre ambos.
"""

# Entrada de datos
anio_inicial = int(input("Ingrese el año inicial: "))
anio_final = int(input("Ingrese el año final: "))

# Proceso
anios = anio_final - anio_inicial
meses = anios * 12

# Salida
print(f"El número de meses entre {anio_inicial} y {anio_final} es: {meses}")
