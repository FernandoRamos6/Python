#Se escriben entre corchetes[]
'''
familia = ["mama", "papa", "hermanos"]
print (familia)

for dato in familia:      #Agrega mas estetica a la hora de mostrat los datos
    print(dato)

###################################################################

#Las listas son mutables   Se puede modificar un valor
grupos = [21, 22, 23, 51, 52]
print (grupos)



grupos[0] = 12
print(grupos)

grupos[1] = 500
print(grupos)

#En corchetes se coloca el espacio que ocupa un dato en la lista

##################################################################


#Buscar en listas
lista = ["android", "ios", "symbian", "windows mobile"]

buscar = "android"

if buscar in lista:
    print (f' {buscar} se encontro en la lista de sistemas')
else:
    print (f' {buscar} no se encontro en la lista de sistemas')
#################################################################

#Convertir lista a tupla con metodo tuple
lista2=['perro', 'gato', 'caballo', 'perico']
print(lista2)
tupla1=tuple(lista2)
print(tupla1)'''

#Agregar datos a listas(metodo append)
listaprueba=[1, 2, 3, 4, 5]
listaprueba.append(6)
print(listaprueba)
#Agregar datos en medio (metodo insert)
listaprueba.insert(6, 10)
print(listaprueba)
#Agregar varios elementos(metodo extend)
listaprueba.extend(["Fer", "Bartolo", "Grif"])
print(listaprueba)
#Saber el indice de un elemento
print(listaprueba.index("Fer"))
#Comprobar en lista
print("Bartolo" in listaprueba)
#Eliminar elementos(Metodo remove)
listaprueba.remove("Grif")
print(listaprueba)
#Elimiar ultimo elemento(Metodo pop)
listaprueba.pop()
print(listaprueba)
#Sumar listas
listaprueba2=[10, 20, 30, 40, 50]
lista3=listaprueba+listaprueba2
print(lista3)