# -*- coding: utf-8 -*-
"""
Programa: Cálculo del área de un círculo
Descripción: Solicita el radio de un círculo, calcula su área utilizando
             la constante PI y muestra el resultado en pantalla.
"""

# Constantes
PI = 3.1416

# Entrada de datos
radio = float(input("Ingrese el radio del círculo: "))

# Proceso
area = PI * (radio ** 2)

# Salida
print(f"El área del círculo de radio {radio} es: {area:.2f}")
