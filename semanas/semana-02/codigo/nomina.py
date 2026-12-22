# -*- coding: utf-8 -*-
"""
Programa interactivo para calcular la nómina de un empleado.
Versión para ejecución local (Spyder / Visual Studio Code / terminal).
"""

# Constantes
TASA_SALUD = 0.10
TASA_PENSION = 0.05

# Entradas
nombre = input("Ingrese el nombre del trabajador: ")
documento = input("Ingrese el documento del empleado: ")
num_horas = float(input("Ingrese el número de horas trabajadas: "))
valor_hora = float(input("Ingrese el valor de cada hora: "))

# Proceso
salario_base = num_horas * valor_hora
imp_salud = salario_base * TASA_SALUD
imp_pension = salario_base * TASA_PENSION
salario_neto = salario_base - (imp_salud + imp_pension)

# Salida
print("=" * 55)
print("RECIBO DE PAGO")
print(f"Trabajador: {nombre} (Documento: {documento})")
print("-" * 55)
print(f"Salario base:        ${salario_base:,.2f}")
print(f"Impuesto de salud:   ${imp_salud:,.2f}")
print(f"Impuesto de pensión: ${imp_pension:,.2f}")
print("-" * 55)
print(f"Salario neto:        ${salario_neto:,.2f}")
print("=" * 55)
