#
#Juan David vega Medina
#
#ree una función llamada analizar_texto(*args, **kwargs) que:
#Reciba múltiples cadenas de texto (usando *args).
#Reciba parámetros opcionales (kwargs) como:
#contar_vocales=True/False
#contar_palabras=True/False
#Según las opciones enviadas, imprima la cantidad total de vocales o palabras.


# --------------------------------------------------------
# Ejercicio 3 - Versión mejorada y funcional
# --------------------------------------------------------
# - Función: analizar_texto(*args, **kwargs)
# - Opciones por kwargs: contar_vocales (True/False), contar_palabras (True/False)
# - Soporta vocales acentuadas y ñ, ignora puntuación al contar palabras.
# --------------------------------------------------------

import re
from collections import Counter

def analizar_texto(*args, **kwargs):
    """
    Analiza uno o varios textos recibidos por *args.
    Parámetros por kwargs:
      - contar_vocales: True/False (por defecto False)
      - contar_palabras: True/False (por defecto False)

    La función imprime los resultados solicitados y devuelve un diccionario
    con las claves 'vocales' y/o 'palabras' cuando correspondan.
    """
    # Sacamos las banderas del diccionario kwargs (cumplimos la firma requerida)
    contar_vocales = kwargs.get('contar_vocales', False)
    contar_palabras = kwargs.get('contar_palabras', False)

    # Si no se pidió nada, avisamos y salimos
    if not (contar_vocales or contar_palabras):
        print("No se solicitó ninguna opción: usar contar_vocales=True y/o contar_palabras=True.")
        return {}

    # Unimos todos los textos (si no hay, detectamos y salimos)
    textos = " ".join(args).strip()
    if not textos:
        print("No se recibieron textos para analizar.")
        return {}

    resultado = {}

    # ---------------- Contar vocales ----------------
    if contar_vocales:
        # conjunto de vocales en minúscula (incluye acentos y ü)
        vocales = set("aeiouáéíóúü")
        # transformamos todo a minúsculas y contamos caracteres que estén en el conjunto
        total_vocales = sum(1 for ch in textos.lower() if ch in vocales)
        resultado['vocales'] = total_vocales
        # salida amigable
        print(f"Cantidad de vocales encontradas: {total_vocales}")

    # ---------------- Contar palabras ----------------
    if contar_palabras:
        # usamos regex para extraer secuencias de letras (incluye ñ y vocales acentuadas)
        # así evitamos contar puntuación o números como palabras
        palabras = re.findall(r"[A-Za-zÁÉÍÓÚáéíóúÜüÑñ]+", textos)
        total_palabras = len(palabras)
        resultado['palabras'] = total_palabras
        print(f"Cantidad de palabras encontradas: {total_palabras}")

    # devolvemos un diccionario por si el llamador necesita los datos
    return resultado


# ---------------- Runner interactivo ----------------
# Esto permite ejecutar el script directamente y ver resultados sin
# añadir ejemplos "duros" dentro del código.
if __name__ == "__main__":
    print("Introduce frases (una por línea). Escribe 'fin' para terminar la entrada.")
    entradas = []
    while True:
        linea = input("> ")
        if linea.strip().lower() == "fin":
            break
        if linea.strip():
            entradas.append(linea)

    if not entradas:
        print("No ingresaste ninguna frase. Saliendo.")
    else:
        def confirmar(prompt):
            r = input(prompt).strip().lower()
            return r in ("s", "si", "y", "yes")

        cv = confirmar("¿Contar vocales? (s/n): ")
        cp = confirmar("¿Contar palabras? (s/n): ")

        if not (cv or cp):
            print("No se seleccionó ninguna opción. Fin.")
        else:
            # llamamos a la función; devuelve un dict con los conteos también
            resultado = analizar_texto(*entradas, contar_vocales=cv, contar_palabras=cp)
            # Si quieres usar resultado en código, ya lo tienes en la variable 'resultado'.
