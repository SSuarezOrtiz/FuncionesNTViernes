import random
def crearNotasEstudiantes(cantidadNotas):
    notas = []
    for _ in range(cantidadNotas):
       notas.append(random.randint(1,5))
    return notas
