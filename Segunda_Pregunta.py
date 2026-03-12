# 2. Defina una función con parámetros por omisión llamada calcular_descuento(precio, descuento=10) que:
def calcular_descuento(precio, descuento=10):
    precio_final = precio - (precio * descuento / 100)
    return precio_final
total_a_pagar = 0
for i in range(3):
    precio = float(input("Ingrese el precio del producto {}: ".format(i + 1)))
    total_a_pagar += calcular_descuento(precio)
print("El total a pagar después del descuento es: {:.2f}".format(total_a_pagar))

# La función calcular_descuento toma dos parámetros: precio y descuento, donde descuento tiene un valor por defecto de 10.
# Dentro de la función, se calcula el precio final aplicando el descuento al precio original y se retorna ese valor.
# Luego, se inicializa una variable total_a_pagar en 0 para acumular el total de los precios después del descuento.
# Se utiliza un ciclo for para pedir al usuario que ingrese el precio de 3 productos. 
# En cada iteración, se convierte el input a un número flotante y se suma el resultado de calcular_descuento al total_a_pagar.
# Finalmente, se imprime el total a pagar después de aplicar el descuento a cada producto, formateado a dos decimales.