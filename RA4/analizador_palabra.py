def primera_letra(palabra: str) -> str:
    """
    Función que devuelve la primera letra de la palabra.

    Args:
        palabra (str): La palabra de la cual se desea obtener la primera letra.

    Returns:
        str: La primera letra de la palabra.
    """
    if palabra:
        return palabra[0]
    return ""

def ultima_letra(palabra: str) -> str:
    """
    Función que devuelve la última letra de la palabra.

    Args:
        palabra (str): La palabra de la cual se desea obtener la última letra.

    Returns:
        str: La última letra de la palabra.
    """
    if palabra:
        return palabra[-1]
    return ""

def palabra_invertida(palabra: str) -> str:
    """
    Función que devuelve la palabra invertida.

    Args:
        palabra (str): La palabra que se desea invertir.

    Returns:
        str: La palabra invertida.
    """
    return palabra[::-1]

def analizar_palabra(palabra: str) -> str:
    """
    Función que analiza la palabra y devuelve un resultado formateado.

    Args:
        palabra (str): La palabra a analizar.

    Returns:
        str: El resultado formateado del análisis.
    """
    palabra = palabra.strip()
    longitud = len(palabra)
    letra_primera = primera_letra(palabra)
    letra_ultima = ultima_letra(palabra)
    mayusculas = palabra.upper()
    minusculas = palabra.lower()
    invertida = palabra_invertida(palabra)
    num_veces_a = palabra.lower().count('a')

    return f"""Longitud: {longitud}
    Primera letra: {letra_primera}
    Última letra: {letra_ultima}
    Mayúsculas: {mayusculas}
    Minúsculas: {minusculas}
    Invertida: {invertida}
    Número de veces que aparece 'a': {num_veces_a}"""


def main() -> None:
    """
    Programa principal que ejecuta el analizador de palabras.
    """

    # Solicitar al usuario que ingrese una palabra
    palabra = input("Ingrese una palabra para analizar: ")

    resultado = analizar_palabra(palabra)

    # Analizar la palabra y mostrar el resultado
    print(f"Resultado del análisis:\n{resultado}")

if __name__ == "__main__":
    main()
