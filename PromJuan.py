# Programa para calcular el promedio de 5 alumnos

suma = 0

for i in range(5):
    nombre = input("Ingresa el nombre del alumno: ")
    calificacion = float(input(f"Ingresa la calificación de {nombre}: "))

    suma = suma + calificacion

promedio = suma / 5

print("\nEl promedio final es:", promedio)
