# -*- coding: utf-8 -*-
"""
Programa: Cálculo del área de un triángulo
Descripción: Solicita la base y la altura de un triángulo, calcula su área
             y muestra el resultado formateado en pantalla.
"""

# Entrada de datos
base = float(input("Ingrese la base del triángulo: "))
altura = float(input("Ingrese la altura del triángulo: "))

# Proceso
area = (base * altura) / 2

# Salida
print(f"El área del triángulo es: {area:.2f}")
