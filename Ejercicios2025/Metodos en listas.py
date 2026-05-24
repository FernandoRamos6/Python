#Las listas son mutables, lo que significa que muchos métodos modifican la lista original.

#.append(x)	Agrega x al final de la lista
lista = ['Luis', 'Fernando', 45, 'Maria', 98]
lista.append(147)
print(lista)


#.extend(iterable)	Agrega todos los elementos de un iterable (otra lista, por ejemplo)
lista = ['Carlos', 48, 'Luis', 74]
lista2 =['Zaneth', 'Perreke']   #Puedes unir listas
lista.extend(lista2)
print(lista)


#.insert(i, x)	Inserta x en la posición i
lista = ['gato', 'perro', 45, 'Hola']
lista.insert(1, 'Fernando') #posicion, elemento
print(lista)    #Si usas un indice negativo comenzara desde el ultimo


#.remove(x)	Elimina la primera ocurrencia de x
lista = ['gato', 'perro', 'perico']
lista.remove('perro')
print(lista)


#.pop([i])	Elimina y devuelve el elemento en la posición i (o el último si no se especifica)
lista = ['gato', 'perro', 'perico', 'hamster']
lista.pop(2)
print(lista)


#.clear()	Elimina todos los elementos de la lista
lista = ['casa', 'cielo', 'globo']
lista.clear()
print(lista)


#.index(x)	Devuelve el índice de la primera ocurrencia de x
lista = ['casa', 'perro', 'gato', 'fernando']
print(lista.index('fernando'))


#.count(x)	Cuenta cuántas veces aparece x
lista = ['casa', 'perro', 'gato', 'fernando', 'fernando']
print(lista.count('fernando'))


#.sort()	Ordena la lista en orden ascendente (modifica la lista)
lista = ['casa', 'perro', 'gato', 'fernando']
lista.sort()
print(lista)


#.reverse()	Invierte el orden de la lista
lista = ['casa', 'perro', 'gato', 'fernando']       #Solamente invierte no los ordena
lista.reverse()                                     #Si lo ejecutas dos veces los ordena de nuevo   
print(lista)


#.copy()	Devuelve una copia de la lista
lista = ['casa', 'perro', 'gato', 'fernando']
lista2 = lista.copy()
print(lista2)
