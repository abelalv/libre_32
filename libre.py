import numpy as np
import math


def analizar_analizar_diferencia_de_cubos(radio_exterior, radio_interior): 
    """
    Analiza el impacto de errores comunes al calcular el volumen de una capa cilíndrica.
    Comparación entre:
    - Cálculo correcto: 4/3π(R^3 - r^3)
    - Cálculo erróneo: 4/3π(R - r)^3
    """
    # Cálculo correcto
    volumen_correcto = (4/3) * math.pi * (radio_exterior**3 - radio_interior**3)

    # Error común: cuadrado de la diferencia
    volumen_erroneo = (4/3) * math.pi * (radio_exterior - radio_interior)**3

    # Diferencia entre ambos cálculos
    diferencia = volumen_correcto - volumen_erroneo

    # Resultados
    print("=== Resultados ===")
    print(f"Radio exterior (R): {radio_exterior} m")
    print(f"Radio interior (r): {radio_interior} m")
    print("\n--- Cálculo correcto ---")
    print(f"Volumen correcto (4/3π(R³ - r³)): {volumen_correcto:.2f} m³")
    print("\n--- Cálculo erróneo ---")
    print(f"Volumen erróneo (4/3π(R - r)³): {volumen_erroneo:.2f} m³")
    print("\n--- Diferencia entre ambos ---")
    print(f"Diferencia: {diferencia:.2f} m³")
    return 