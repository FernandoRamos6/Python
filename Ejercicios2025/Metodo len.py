'''Escribí un programa que solicite al usuario el ingreso de un texto y almacene ese texto en una variable. 
A continuación, mostrar en pantalla la primera letra del texto ingresado. 
Luego, solicitar al usuario que ingrese un número positivo menor a la cantidad de caracteres que tiene el 
texto que ingresó (por ejemplo, si escribió la palabra “HOLA”, tendrá que ser un número entre 0 y 4) 
y almacenar este número en una variable llamada indice.
Mostrar en pantalla el carácter del texto ubicado en la posición dada por indice.'''

texto = input("Ingrese un texto: ")
print (f"Su primera letra de texto es: {texto[0]}")
pass


lectura = len(texto)                                #metodo len cuenta los caracteres
print (f"Su texto tiene {lectura} caracteres")      #f string para añadir variables 


indice = int(input ("Ingrese un numero menor a los caracteres: "))
if indice > lectura:
    print("Ingrese un numero valido.. ")
else:
    print (f"Su caracter fue: {texto[indice -1]}")   #Las llaves pertecen a fstring para añadir la variable texto
                                                     #El -1 en los corchetes es porque len empieza a contar desde 0
                                                     #Se selecciona el texto y los corcehtes seleccionan el caracter
                                                     #Los corchetes refieren a seleccionar a un caracter
