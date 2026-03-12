# 4. Implemente un programa que use try–except para:
def dividir_numeros():
    try:
        num1 = int(input("Ingrese el primer número entero: "))
        num2 = int(input("Ingrese el segundo número entero: "))
        resultado = num1 / num2
        print("El resultado de {} dividido entre {} es: {:.2f}".format(num1, num2, resultado))
    except ValueError:
        print("Error: Debe ingresar números enteros.")
    except ZeroDivisionError:
        print("Error: No se puede dividir entre cero.")
dividir_numeros()

# El código implementa una función llamada dividir_numeros() que solicita al usuario ingresar dos números enteros. 
# Luego, intenta realizar la división de esos números. 
# Si el usuario ingresa un valor no numérico, se captura la excepción ValueError y se muestra un mensaje de error indicando que se deben ingresar números enteros. 
# Si el usuario intenta dividir entre cero, se captura la excepción ZeroDivisionError y se muestra un mensaje de error indicando que no se puede dividir entre cero. 
# El programa utiliza bloques try-except para manejar estas situaciones de error de manera adecuada, 
# asegurando que el programa no se detenga abruptamente y proporcionando retroalimentación clara al usuario sobre lo que salió mal.