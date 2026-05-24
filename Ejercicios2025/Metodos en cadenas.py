#Las cadenas son inmutables, por lo tanto, todos los métodos devuelven una nueva cadena sin modificar la original.


#.lower()	Convierte a minúsculas
cadena = "HOLA COMO ESTAS".lower()
print(cadena)


#.upper()	Convierte a mayúsculas
cadena = ("hola como estas").upper()
print(cadena)


#.capitalize()	Pone la primera letra en mayúscula
cadena = ("hola como estas").capitalize()
print(cadena)


#.title()	Pone en mayúscula la primera letra de cada palabra
cadena = "hola como estas".title()
print(cadena)


#.strip()	Elimina espacios en blanco (o caracteres) al inicio y final
cadena = "  Hola como estas  ".strip()
print(cadena)


#.lstrip()	Elimina espacios al inicio
cadena = "   Hola como estas".lstrip()
print(cadena)


#.rstrip()	Elimina espacios al final
cadena ="Hola como estas   ".rstrip()
print(cadena)


#.replace(a, b)	Reemplaza subcadenas a por b
cadena = "Hola como estas".replace('como', 'que tal')
print(cadena)


#.find(sub)	Devuelve la posición de la primera ocurrencia de sub o -1
cadena = "Hola como estas"
indice_Cadena = cadena.find('s')        #Es como index pero busca por letra y retorna el num de indice
print(indice_Cadena)


#.index(sub)	Como find, pero lanza error si no encuentra
cadena = "Hola como estas"
print(cadena.index('c'))



#.count(sub)	Cuenta cuántas veces aparece sub
cadena = "Hola como estas"
print(cadena.count('a'))


#.startswith(sub)	Devuelve True si empieza con sub
cadena = "Hola como estas"
valor = "Hola"
print(cadena.startswith(valor))


#.endswith(sub)	Devuelve True si termina con sub
cadena = "Hola como estas"
valor = "Hola"
print(cadena.endswith(valor))


#.split(sep)	Divide la cadena en partes usando sep
cadena = "Hola como estas"      #Convierte una cadena en una lista
print(cadena.split())


#.join(lista)	Une elementos de una lista en una cadena, usando el string actual como separador
cadena = "Hola como estas"      #Aqui es lo iverso convierte una lista a una cadena
lista = ''.join(cadena)
print(lista)


#.isalpha()	True si todos los caracteres son letras
cadena = "Hola como estas"      #En este caso retorna falso por que los espacion no cuentan como solo letra
print(cadena.isalpha())

cadena2 = "Holacomoestas"
print(cadena2.isalpha())


#.isdigit()	True si todos los caracteres son dígitos
cadena = "8120070439"
print(cadena.isdigit())


#.isalnum()	True si todos los caracteres son letras o dígitos
cadena = "HolaFernando6"
print(cadena.isalnum())


#.isspace()	True si solo hay espacios
cadena = "      "
print(cadena.isspace())


#.islower()	True si todos los caracteres están en minúsculas
cadena = "Hola como estas"
print(cadena.islower())


#.isupper()	True si todos los caracteres están en mayúsculas
cadena = "Hola como estas"
print(cadena.isupper())