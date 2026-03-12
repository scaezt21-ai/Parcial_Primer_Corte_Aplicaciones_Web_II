# 5. Sistema de gestión de estudiantes (mini-proyecto parcial).
estudiantes = []
while True:
    nombre = input("Ingrese el nombre del estudiante (o 'fin' para terminar): ")
    if nombre.lower() == "fin":
        break
    try:
        nota = float(input("Ingrese la nota de {}: ".format(nombre)))
        estudiantes.append({"nombre": nombre, "nota": nota})
    except ValueError:
        print("Error: La nota debe ser un número.")
def promedio_notas(estudiantes):
    if not estudiantes:
        return 0
    total = sum(estudiante["nota"] for estudiante in estudiantes)
    return total / len(estudiantes)
def mejor_estudiante(estudiantes):
    if not estudiantes:
        return None
    mejor = max(estudiantes, key=lambda x: x["nota"])
    return mejor["nombre"], mejor["nota"]
def peor_estudiante(estudiantes):
    if not estudiantes:
        return None
    peor = min(estudiantes, key=lambda x: x["nota"])
    return peor["nombre"], peor["nota"]
def reporte_final(estudiantes):
    num_estudiantes = len(estudiantes)
    promedio = promedio_notas(estudiantes)
    mejor = mejor_estudiante(estudiantes)
    peor = peor_estudiante(estudiantes)
    print("\nReporte Final:")
    print("Número de estudiantes: {}".format(num_estudiantes))
    print("Promedio de notas: {:.2f}".format(promedio))
    if mejor:
        print("Mejor estudiante: {} con nota {:.2f}".format(mejor[0], mejor[1]))
    if peor:
        print("Peor estudiante: {} con nota {:.2f}".format(peor[0], peor[1]))
reporte_final(estudiantes)

# El programa comienza creando una lista vacía llamada estudiantes para almacenar los datos de cada estudiante.
# Luego, se utiliza un ciclo while para permitir al usuario ingresar el nombre y la nota de cada estudiante.
# El ciclo se detiene cuando el usuario ingresa "fin". Dentro del ciclo, se intenta convertir la nota a un número flotante. 
# Si el usuario ingresa un valor no numérico, se captura la excepción ValueError y se muestra un mensaje de error.
# Se definen tres funciones: promedio_notas(estudiantes) para calcular el promedio de las notas, 
# mejor_estudiante(estudiantes) para encontrar el estudiante con la nota más alta, y peor_estudiante(estudiantes) para encontrar el estudiante con la nota más baja.
# La función reporte_final(estudiantes) se encarga de imprimir el reporte final con el número de estudiantes, el promedio de notas, el mejor estudiante y el peor estudiante.
# Finalmente, se llama a la función reporte_final(estudiantes) para mostrar el resultado al usuario. 
