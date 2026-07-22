import math

# Calcula la raíz cuadrada mediante el método de Newton.
def raiz_newton(n, tolerancia=1e-10):
    if n < 0:
        raise ValueError("No se puede calcular raíz de negativo")

    estimacion = n / 2.0

    # Repite el cálculo hasta alcanzar la tolerancia indicada.
    while True:
        nueva = 0.5 * (estimacion + n / estimacion)

        if abs(nueva - estimacion) < tolerancia:
            return nueva

        estimacion = nueva

try:
    # Solicita un número al usuario.
    num = float(input("Número: "))

    # Calcula la raíz con dos métodos.
    r1 = math.sqrt(num)
    r2 = raiz_newton(num)

    print(f"math.sqrt: {r1}, Newton: {r2:.10f}")

    # Compara ambos resultados.
    if abs(r1 - r2) < 1e-9:
        print("Resultados coinciden")
    else:
        print("Diferencia significativa")

except ValueError as e:
    print("Error:", e)