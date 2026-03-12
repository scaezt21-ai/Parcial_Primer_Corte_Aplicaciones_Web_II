# 1. Cree un programa que pida al usuario un número entero positivo y:
def es_primo(num):
    if num < 2:
        return False
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            return False
    return True
def imprimir_primos(n):
    primos = []
    for num in range(2, n + 1):
        if es_primo(num):
            primos.append(num)
    print("Números primos menores o iguales a {}: {}".format(n, primos))
    print("Cantidad de números primos encontrados: {}".format(len(primos)))
try:
    numero = int(input("Ingrese un número entero positivo: "))
    if numero < 0:
        print("Error: El número debe ser positivo.")
    else:
        imprimir_primos(numero)
except ValueError:
    print("Error: Debe ingresar un número entero válido.")

# El programa define una función es_primo(num) que verifica si un número es primo o no.
# La función imprimir_primos(n) genera una lista de números primos menores o iguales a n y luego imprime esa lista junto con la cantidad de primos encontrados.
# El programa solicita al usuario que ingrese un número entero positivo. 
# Si el número es negativo, se muestra un mensaje de error. 
# Si el usuario ingresa un valor no numérico, se captura la excepción ValueError y se muestra un mensaje de error indicando que se debe ingresar un número entero válido.