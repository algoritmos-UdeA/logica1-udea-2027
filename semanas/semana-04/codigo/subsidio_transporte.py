# -*- coding: utf-8 -*-
"""
Programa: Subsidio de transporte (alternativa doble)
Descripción: Otorga un subsidio del 30 % del salario base si este es menor
             que el salario mínimo y muestra el salario neto del empleado.
"""

# Constantes
SALARIO_MIN = 2000000
TASA_SUBSIDIO = 0.30

# Entradas
documento = input("Digite el documento del empleado: ")
sal_base = float(input("Digite el salario base: "))

# Proceso
if sal_base < SALARIO_MIN:
    subsidio = TASA_SUBSIDIO * sal_base
else:
    subsidio = 0.0

sal_neto = sal_base + subsidio

# Salida
print(f"Empleado {documento} | Subsidio: ${subsidio:,.2f} | Salario neto: ${sal_neto:,.2f}")
