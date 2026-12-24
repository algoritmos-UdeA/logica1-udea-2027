# -*- coding: utf-8 -*-
"""
Programa: Nómina semanal con horas extra e impuestos por tramos
Descripción: Calcula el salario base (recargo de 1.5x sobre horas > 35),
             aplica impuestos progresivos por tramos y muestra la colilla.
"""

# Constantes
HORAS_NORMALES = 35
TARIFA_EXTRA = 1.5
TRAMO_1 = 300000
TRAMO_2 = 450000
TASA_TRAMO_2 = 0.20
TASA_TRAMO_3 = 0.30

# Inicialización
impuesto = 0.0

# Entradas
nom = input("Digite el nombre del trabajador: ")
hr_trabajadas = float(input("Digite las horas trabajadas: "))
hr_precio = float(input("Digite la tarifa por hora: "))

# Parte 1: Cálculo del salario base
if hr_trabajadas <= HORAS_NORMALES:
    sal_base = hr_trabajadas * hr_precio
else:
    hr_extra = hr_trabajadas - HORAS_NORMALES
    sal_base = HORAS_NORMALES * hr_precio + TARIFA_EXTRA * hr_precio * hr_extra

# Parte 2: Cálculo de impuestos por tramos
if sal_base <= TRAMO_1:
    impuesto = 0.0
elif sal_base <= TRAMO_2:
    impuesto = TASA_TRAMO_2 * (sal_base - TRAMO_1)
else:
    impuesto = (
        TASA_TRAMO_2 * (TRAMO_2 - TRAMO_1)
        + TASA_TRAMO_3 * (sal_base - TRAMO_2)
    )

sal_neto = sal_base - impuesto

# Salida
print("=" * 42)
print("COLILLA DE PAGO".center(42))
print("=" * 42)
print(f"{'Empleado:':<20}{nom}")
print(f"{'Horas trabajadas:':<20}{hr_trabajadas:.1f}")
print(f"{'Tarifa por hora:':<20}${hr_precio:,.2f}")
print("-" * 42)
print(f"{'Salario base:':<20}${sal_base:,.2f}")
print(f"{'Impuesto:':<20}-${impuesto:,.2f}")
print("-" * 42)
print(f"{'Salario neto:':<20}${sal_neto:,.2f}")
print("=" * 42)
