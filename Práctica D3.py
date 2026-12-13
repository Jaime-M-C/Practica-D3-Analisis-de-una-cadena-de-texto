"""Práctica D3 · Análisis de una cadena de texto.



VOCALES = "aeiouáéíóúü"


def contar_caracteres(frase):
    """Número total de caracteres (espacios incluidos)."""
    total = 0
    for _ in frase:
        total += 1
    return total


def contar_vocales(frase):
    """Número de vocales (con o sin tilde)."""
    total = 0
    for letra in frase.lower():
        if letra in VOCALES:
            total += 1
    return total


def contar_consonantes(frase):
    """Número de consonantes: letras que no son vocales."""
    total = 0
    for letra in frase.lower():
        if letra.isalpha() and letra not in VOCALES:
            total += 1
    return total


def contar_digitos(frase):
    """Número de dígitos."""
    total = 0
    for caracter in frase:
        if caracter.isdigit():
            total += 1
    return total


def contar_espacios(frase):
    """Número de espacios."""
    total = 0
    for caracter in frase:
        if caracter == " ":
            total += 1
    return total


def letra_mas_repetida(frase):
    """Devuelve (letra, veces) de la letra más repetida, o (None, 0) si no hay.

    Búsqueda del máximo: se parte de la primera letra, no de 0. En caso de
    empate gana la que aparece antes en la frase.
    """
    mejor_letra = None
    mejor_veces = 0
    for letra in frase.lower():
        if not letra.isalpha():
            continue
        veces = frase.lower().count(letra)
        if veces > mejor_veces:
            mejor_letra = letra
            mejor_veces = veces
    return mejor_letra, mejor_veces


def invertir(frase):
    """Devuelve la frase al revés, construida con un bucle (sin [::-1])."""
    resultado = ""
    for caracter in frase:
        resultado = caracter + resultado
    return resultado


def es_palindromo(frase):
    """True si la frase es palíndromo ignorando espacios y mayúsculas.

    La frase vacía se considera palíndromo (se lee igual en ambos sentidos).
    """
    sin_espacios = ""
    for caracter in frase.lower():
        if caracter != " ":
            sin_espacios += caracter
    izquierda = 0
    derecha = len(sin_espacios) - 1
    while izquierda < derecha:
        if sin_espacios[izquierda] != sin_espacios[derecha]:
            return False
        izquierda += 1
        derecha -= 1
    return True


def informe(frase):
    """Muestra el informe completo de la frase."""
    letra, veces = letra_mas_repetida(frase)
    print("--- Informe ---")
    print(f"Caracteres:   {contar_caracteres(frase)}")
    print(f"Vocales:      {contar_vocales(frase)}")
    print(f"Consonantes:  {contar_consonantes(frase)}")
    print(f"Dígitos:      {contar_digitos(frase)}")
    print(f"Espacios:     {contar_espacios(frase)}")
    if letra is None:
        print("Letra más repetida: ninguna (la frase no tiene letras)")
    else:
        print(f"Letra más repetida: '{letra}' ({veces} veces)")
    print(f"Palíndromo:   {'sí' if es_palindromo(frase) else 'no'}")
    print(f"Al revés:     {invertir(frase)}")


def main():
    frase = input("Escribe una frase: ")
    informe(frase)


if __name__ == "__main__":
    main()