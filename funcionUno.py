def crearListadeEstudiantes (cantidadEstudiantes):
    estudiantes = []
    for i in range(cantidadEstudiantes):
       estudiante = {}
       estudiante["id"] = input("Ingrese el ID del estudiante: ")
       estudiante["nombres"] = input("Ingrese los nombres del estudiante: ")
       estudiante["documento"] = input("Ingrese el documento del estudiante: ")
       estudiante["correo"] = input("Ingrese el correo del estudiante: ")
       estudiante["promedio"] = input("Ingrese el promedio del estudiante: ")
       estudiante["semestre"] = input("Ingrese el semestre del estudiante: ")
       estudiante["esBecado"] = input("Ingrese si el estudiante es becado (si/no): ")
       estudiantes.append(estudiante)
    return estudiantes

#invocando la funcion
resultado = crearListadeEstudiantes(2)
print(resultado)
