# Función que verifica si una frase es un palíndromo.
def es_palindromo(texto):
    texto = texto.lower()
    limpio = ""

    # Elimina los espacios de la cadena.
    for caracter in texto:
        if caracter != " ":
            limpio += caracter

    return limpio == limpio[::-1], limpio

# Solicita una frase al usuario.
entrada = input("Ingrese una frase: ")

resultado, cadena_limpia = es_palindromo(entrada)

# Muestra el resultado.
if resultado:
    print("Es un palíndromo")
else:
    print("No es palíndromo")

print("Longitud de la cadena limpia:", len(cadena_limpia))