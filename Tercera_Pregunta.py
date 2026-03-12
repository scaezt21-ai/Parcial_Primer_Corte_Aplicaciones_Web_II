# 3. Cree una función llamada analizar_texto(*args, **kwargs) que:
def analizar_texto(*args, **kwargs):
    contar_vocales = kwargs.get('contar_vocales', False)
    contar_palabras = kwargs.get('contar_palabras', False)
    if contar_vocales:
        total_vocales = sum(texto.lower().count(vocal) for texto in args for vocal in 'aeiou')
        print("Total de vocales:", total_vocales)
    if contar_palabras:
        total_palabras = sum(len(texto.split()) for texto in args)
        print("Total de palabras:", total_palabras)
analizar_texto("Hola mundo", "Python es genial", contar_vocales=True, contar_palabras=True)

# Comentarios que explican el código:
# La función analizar_texto recibe un número variable de argumentos de texto (*args) y parámetros opcionales (**kwargs).
# Se extraen las opciones contar_vocales y contar_palabras de kwargs, con valores por defecto False.
# Si contar_vocales es True, se calcula el total de vocales sumando la cantidad de cada vocal (a, e, i, o, u) en cada texto.
# Si contar_palabras es True, se calcula el total de palabras sumando la cantidad de palabras en cada texto (usando split()).
# Finalmente, se imprimen los resultados según las opciones seleccionadas.