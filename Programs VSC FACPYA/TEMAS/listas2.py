#Ordenar listas
'''
listaorig = [8, 2, 4]
print(listaorig)        #Ordena de manera ascendente
listaorig.sort()        #No puedes volver a acomodar como antes la lista
print(listaorig)

listaorig2 = [4, 7, 20]     #Sorted hace una copia de seguridad en la lista
print(listaorig2)           #Para poder vovler los datos a como estaban
listaorig2.sorted()
print(listaorig2)
'''
#Copiar listas
lista1 = [10, 20, 30, 40 ,50]
lista2 = [1, 2, 3, 4, 5]

copia1 = lista1.copy()
copia2 = lista2[:]

print(copia1)
print(copia2)

