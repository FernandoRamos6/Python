'''La función map() nos permite aplicar de manera secuencial una función, que acepta un único argumento, a cada elemento de un iterable y genera una instancia de clase map; este objeto resultante almacenará todos los valores que la función aplicada mediante map() a la secuencia recorrida haya producido.

La sintaxis para utilizar map() es la siguiente: map(x, y) - Donde x es la función a aplicar y y es la secuencia a recorrer.

En el ejemplo a continuación comenzaremos por definir la secuencia a recorrer y después una sencilla función para aplicar mediante map().'''
#
lista_numeros = [1,2,3,4,5,6]
def al_doble(valor1):
    return valor1 + valor1

numeros_al_doble = map(al_doble, lista_numeros)

#for resultado in numeros_al_doble:
#  print(resultado)

resultado_en_lista = list(numeros_al_doble)
print(f"El doble de cada elemento de la lista original : {resultado_en_lista}")


#Versión comprensión de listas
#resultado_por_comprension = [al_doble(valor) for valor in lista_numeros]
#print(resultado_por_comprension)