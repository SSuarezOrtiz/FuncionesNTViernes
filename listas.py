
import random
notas = []
for i in range (5):
    notaSimunlada = random.randint(1,5)
    notas.append(notaSimunlada)  

#metodos para tranformar,modificar o administrar las listas

notas.insert(0,80) #inserta un elemento en la posicion indicada
notas.remove(80) #elimina el elemento indicado
notas.pop(0) #elimina el elemento en la posicion indicada
notas.sort(reverse=True) #ordena la lista de mayor a menor
notas.sort() #ordena la lista de menor a mayor
#notas.clear() #elimina todos los elementos de la lista
print(notas)