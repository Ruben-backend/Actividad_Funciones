# Función principal del programa.
def main():
    contador = 0

    # Lee palabras hasta que el usuario ingrese un espacio.
    while True:
        entrada = input("Palabra o número (espacio termina): ")

        if entrada == " ":
            break

        try:
            if entrada.isdigit():
                entrada = str(entrada)

            # Convierte el texto a mayúsculas.
            print(entrada.upper())
            contador += 1

        except Exception as e:
            print("Error:", e)

    # Muestra el total de palabras procesadas.
    print("Programa terminado")
    print("Cantidad de palabras procesadas:", contador)

main()