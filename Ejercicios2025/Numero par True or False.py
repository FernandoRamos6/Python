#Escribí un programa para solicitar al usuario el ingreso de un número entero 
# y que luego imprima un valor de verdad dependiendo de si el número es par o no. 
# Recordar que un número es par si el resto, al dividirlo por 2, es 0.

nument = int(input("Ingrese un numero para saber si es par o no "))
es_par = (nument % 2 == 0)
print (f"El numero es par: {es_par}")


#Escribí un programa que le solicite al usuario su edad y la guarde en una variable. 
# Que luego solicite la cantidad de artículos comprados en una tienda y la guarde en otra variable. 
# Finalmente, mostrar en pantalla un valor de verdad (True o False) que indique si el usuario es 
# mayor de 18 años de edad y además compró más de 1 artículo.

edad = int(input("Cual es tu edad: "))
edad = edad > 18
print (edad)

art = int(input("Cuantos articulos compraste "))
art = art > 1
print (art)


#Escribí un programa que, dada una cadena de texto por el usuario, 
# imprima True si la cantidad de caracteres en la cadena es un número par, o False si no lo es

texto = str(input("Escribe un texto: "))
es_par = len (texto)
es_par = (es_par % 2 == 0)
print(es_par)


#Escribí un programa que le pida al usuario ingresar dos palabras 
# y las guarde en dos variables, y que luego imprima True si la 
# primera palabra es menor que la segunda o False si no lo es.

palabra1 = str(input("Escribe una palabra: "))
palabra2 = str(input("Escribe una palabra: "))
par_palabra1 = len(palabra1)
par_palabra2 = len(palabra2)
par_palabra1 = par_palabra1 < par_palabra2
print(par_palabra1)


#Escribí un programa para pedir al usuario su nombre y luego el nombre de otra persona, 
# almacenando cada nombre en una variable. Luego mostrar en pantalla un valor de verdad 
# que indique si: los nombres de ambas personas comienzan con la misma letra ó si terminan 
# con la misma letra. Por ejemplo, si los nombres ingresados son María y Marcos, se mostrará 
# True, ya que ambos comienzan con la misma letra. Si los nombres son Ricardo y Gonzalo se mostrará 
# True, ya que ambos terminan con la misma letra. Si los nombres son Florencia y Lautaro se mostrará 
# False, ya que no coinciden ni la primera ni la última letra.

tenedor = input("Ingrese un nombre: ")      #Se solicitan los datos
cuchara = input("Ingrese otro nombre: ")

primera_letra = tenedor[0].lower()          #Se almacenan en otra variable para modificar
primera_letra2 = cuchara[0].lower()         #Se cambian a minusculas para que no de error(a A, marcaria error)
ultima_letra = tenedor[-1].lower()      #El menos es para seleccionar hacia atras seleccionando el ultimo idice
ultima_letra2 = cuchara[-1].lower()

resultado = (primera_letra == primera_letra2)or(ultima_letra == ultima_letra2)  #Se hace la comparacion
print(resultado)

