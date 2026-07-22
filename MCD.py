import math

# Calcula el MCD utilizando el algoritmo de Euclides.
def mcd(a, b):
    a = abs(a)
    b = abs(b)

    if a == 0 and b == 0:
        return 0

    while b != 0:
        a, b = b, a % b

    return a

# Solicita dos números enteros.
num1 = int(input("Primer número: "))
num2 = int(input("Segundo número: "))

# Calcula el MCD manualmente y con la librería math.
resultado = mcd(num1, num2)
resultado_math = math.gcd(num1, num2)

# Compara ambos resultados.
print(f"MCD calculado: {resultado}")
print(f"MCD con math.gcd: {resultado_math}")
print("Los resultados coinciden" if resultado == resultado_math else "No coinciden")

# Mensaje para el caso especial.
if num1 == 0 and num2 == 0:
    print("Caso especial: ambos números son cero")
else:
    print("Programa terminado")