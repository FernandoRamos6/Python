mitupla = ('Fernando', 'Hola mundo', 45, 'Adios', True)
print(type(mitupla))
print (mitupla[1])  #Se puede llamar por seleccion como en la lista
print (mitupla.count(45))   #Count cuenta cuantas veces se repite el dato
print (mitupla.index('Adios')) #Index encuentra el dato que solicites en que index esta
#Las tuplas no se pueden modificar (añadir o quitar objetos)
#A menos que se modifique el ttipo de dato como las listas

mitupla = list(mitupla) #La tupla se puede modoficar a una lista
print(type(mitupla))    #Aqui ya imprime que es una lista
mitupla.append(45)      #Ya funcionan los metodos para modificar su contenido.
mitupla.pop(0)  #Aqui POP elimina 'Fernando' que es el del indice 0
print(mitupla)

mitupla = tuple(mitupla)    #Aqui ya regresa a tupla de nuevo ya modificada
print(type(mitupla))