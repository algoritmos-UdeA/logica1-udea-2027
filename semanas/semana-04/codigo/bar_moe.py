# -*- coding: utf-8 -*-
"""
Programa: Entrada al bar de Moe (alternativa múltiple con validación)
Descripción: Calcula el precio de la entrada según el sexo ('F'/'f' o 'M'/'m')
             y reporta un aviso si se ingresa una opción no reconocida.
"""

# Constantes
PRECIO_HOMBRE = 10000
PRECIO_MUJER = PRECIO_HOMBRE // 2

# Entrada de datos
sex = input("Digite el sexo (M: Hombre / F: Mujer): ")

# Proceso
if sex == "F" or sex == "f":
    valor_entrada = PRECIO_MUJER
elif sex == "M" or sex == "m":
    valor_entrada = PRECIO_HOMBRE
else:
    print("ERROR: Género no reconocido. Se aplica tarifa normal.")
    valor_entrada = PRECIO_HOMBRE

# Salida
print(f"Valor de la entrada: ${valor_entrada:,.0f}")
