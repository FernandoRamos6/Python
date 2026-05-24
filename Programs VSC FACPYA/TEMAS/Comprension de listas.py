#Imprimir valores cambiados a 10, 20, 30 etc..
"""lista1 = [1, 2, 3, 4, 5]
lista2 = []
posicion = 0
#Version de programador de otro lenguaje.
while posicion < len(lista1):
    lista2.append(lista1[posicion] * 10)
    posicion = posicion + 1
    print(lista2)

#Version de programador inicial en Python
for valor in lista1:
    lista2.append(valor * 10)
    print(lista2)
    
#Version de programador de Python (Con Comprension de Listas)


lista3 = [6, 7, 8, 9, 10]
lista4 = [valor * 10 for valor in lista3]
print (lista4)

#La comprension de listas el for esta dividido en dos, despues del for va la secuencia
#y antes del for los datos o la accion a evaluar.

#Hacer una lista con mil ceros
#En lugar de hacer un bucle while o otra manera se usara una mas adaptada a python usando list comprhension
lista_ceros = [0 for i in range(1000)]
print(lista_ceros)"""

#Comprension de listas condicionales
lista1 = ['a', 'b', 1, 'c', 2, 3, 's']
lista_destino = [valor for valor in lista1 if(isinstance(valor, int))]
print(lista_destino)