#Se escriben con parentesis ()
#Se pueden usar sin parentesis pero no es recomendado(empaquetado de tupla)

tupla1=('perro', 'gato', 'caballo')
print(tupla1)

#Imprimir un solo valor de la tupla
print(tupla1[1])

#Convertir tupla en lista con metodo list
lista1=list(tupla1)
print(lista1)  

#Comprobar datos en tupla
print("Juan" in tupla1)

#Comprobar repeteciones de datos
print(tupla1.count('Juan'))
print(tupla1.count('perro'))

#Comprobar longitud de tupla
print(len(tupla1))

#Para tuplas unitarias debera tener una cma al final
tuplauni=("Fernando",)
print(len(tuplauni))