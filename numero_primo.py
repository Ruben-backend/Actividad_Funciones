# Función que determina si un número es primo.
def es_primo(n):
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False

    # Verifica si tiene divisores impares.
    for i in range(3, int(n ** 0.5) + 1, 2):
        if n % i == 0:
            return False
    return True

# Solicita un número al usuario.
num = int(input("Ingrese un número: "))

# Muestra el resultado.
if es_primo(num):
    print("Es primo")
else:
    print("No es primo")