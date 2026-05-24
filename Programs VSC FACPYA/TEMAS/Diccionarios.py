
#Se escriben entre llaves {}
#Se puede meter cualquier tipo de texto
#Se usa dos puntos para unir
#No puede haber dos claves iguales
diccionario1={"Alemania":"Berlin","Francia":"Berlin", "Mexico":"DF"}
#print(diccionario1["Francia"])

#Agregar datos
diccionario1["Italia"]="Lisboa"
print(diccionario1)

#Corregir datos  #Solo se sobreescribe
diccionario1["Italia"]="Roma"
print(diccionario1)

#Eliminar claves
del diccionario1["Mexico"]
print(diccionario1)


#Diccionario con diferentes tipos de datos
#Agrega datos con los dos puntos
tupla1=("Espana", "Francia", "Reino Unido")
diccionario2={tupla1[0]:"Madrid", tupla1[1]:"Paris", tupla1[2]:"Londres"}
print(diccionario2)

#Acceder a un elemento especifico
print(diccionario2["Francia"])


#Tener un diccionario que en una clave tenga varios resultados
#Usaremos una tupla para meter varios datos
diccionario3={23:"Jordan", "Nombre":"Fernando", "Equipo":10, "Premios":[1994, 1999,2001,2002,2003]}
print(diccionario3)
print(diccionario3["Nombre"])

#Metodos para imprimir valores y claves y longitud
print(diccionario3.keys())
print(diccionario3.values())
print(len(diccionario3))