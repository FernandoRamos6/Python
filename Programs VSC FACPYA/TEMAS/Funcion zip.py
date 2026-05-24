'''Nos permite emparejar iterables emparejando posicionalmente cada elemento con su correspondente.
Esto generará una instancia de la clase zip, el cual puede ser convertido a lista o tupla y en ambos casos cada combinación posicional se transformará en una tupla con los elementos correspondientes a dicha posición.

Cabe mencionar que si alguna secuencia es de menor longitud, el acoplamiento posicional se detendrá al concluir el proceso de la secuencia más corta.
'''

lista_numeros = [1,2,3,4,5,6]
lista_letras = ("a","e","i","o","u", "z", "x", "y")
print(lista_numeros)
print(lista_letras)

resultado_combinado = zip(lista_numeros, lista_letras)
print(f"\nEl tipo del objeto combinado resultante es {type(resultado_combinado)}")

resultado_en_lista = list(resultado_combinado)
print(f"El resultado combinado es: {resultado_en_lista}")