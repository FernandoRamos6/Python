milista = ['Python', '53', False]
print (milista)

print(milista[1])

milista.append ('Fernando') #append añade al final
print(milista)

print(milista[-2]) #El numero negativo llama a la ultima variable

milista.insert (2, 'Nuevo añadido')  #Funciona como el append pero aqui seleccionas el lugar donde lo quieres
print(milista)

milista.remove('Nuevo añadido') #Eliminar seleccionando lo que quieras borrar
print(milista)

milista.pop(0)  #Borra por posicion seleccionada
print(milista)

print (milista.count('53')  )  #Cuenta cuantos objetos hay en la variable

milista.reverse()  #Cambia el orden de la lista
print (milista)

milista.clear()
print(milista)