#Es una secuencia de valores unicos (no se pueden repetir)
#debe tener valores inmutables
'''
#Creacion de conjunto
mi_conjunto = {"A", "B", "C", "D"}

#Creacion de conjunto vacio
conjunto_vacio = set()

#Creacion de conjunto a partir de un iterable ya existente
lista_base = [10, 20, 30, 40, 50]
conjunto_numeros = set(lista_base)
print(conjunto_numeros)
#*****************************************************************************
conjunto_uno = {"Hugo", "Paco", "Luis"}
conjunto_dos= {"Britni", "Llojan", "Luis"}
print("CONJUNTOS")
print(conjunto_uno)
print(conjunto_dos)
print()

#Todos los elementos de ambos conjuntos (UNIÓN)
print("UNIÓN")
print(conjunto_uno | conjunto_dos)
print()

#Aquellos elementos que existen TANTO EN UNO COMO EN OTRO conjunto (INTERSECCIÓN)
print("INTERSECCIÓN")
print(conjunto_uno & conjunto_dos)
print()

#Aquellos elementos en conjunto_uno que NO existen en conjunto_dos (DIFERENCIA)
print("DIFERENCIA")
print(conjunto_uno - conjunto_dos)
print()

#Aquellos elementos que estan en solamente uno de los dos conjuntos, pero no en ambos (DIFERENCIA SIMÉTRICA)
print("DIFERENCIA SIMËTRICA")
print(conjunto_uno ^ conjunto_dos)

#EJEMPLO DE APLICACION
import random

valores = [random.randrange(1, 6) for valor in range(100)]
print(valores)

#Al obtener un conjunto a partir de la lista de valores aleatorios podremos identificar los valores únicos en ella
diferentes = set(valores)
print()
print(diferentes)
'''


#AGREGAR VALOR A CONJUNTO
#Se puede utilizar el método add() para agregar un elemento a un conjunto ya existente, 
# o bien se puede utilizar el método update() para agregar múltiples elementos contenidos en una secuencia.
conjunto = set()

#Agregamos un único elemento
conjunto.add(10)
print(conjunto)

#Agregamos múltiples elementos
conjunto.update([20, 30, 40])
print(conjunto)

#ELIMINAR DATOS DE CONJUNTO
conjunto = {10, 20, 30, 40}
print(conjunto)

#Retiramos un valor que SI existe en el conjunto
conjunto.remove(20)
print(conjunto)

#Intentaremos retirar un valor que NO existe en el conjunto
conjunto.discard(100)
print(conjunto)

#Intentaremos retirar un valor que NO existe en el conjunto
#conjunto.remove(100) #Esto generará un error, ya que el valor 100 no existe en el conjunto
#1. remove(x) - Elimina del conjunto el valor x, si el valor no se encuentra 
#en ese momento en el conjunto se lanzará un error del tipo Key Error.

#2. discard(x) - Elimina del conjunto el valor x, si el valor no se encuentra 
# en ese momento en el conjunto no lanzará un error