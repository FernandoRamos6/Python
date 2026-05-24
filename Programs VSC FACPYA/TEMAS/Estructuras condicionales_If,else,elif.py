print("Cuanto pesas?")
peso=int(input())

if peso <= 65:
    print("Debes comer mas")
elif peso ==70:
    print("Estas saludable")
else:
    print("Tienes unos kilos de mas")

print  ('')

print("Que edad tienes?")
edad=int(input())
if edad >= 18: 
    print ("Eres mayor de edad")
#Tambien se pueden crear condiciones de excepcion con (ELIF)
elif edad >= 16:
    print("Ya casi eres mayor de edad")
else:
    print("Eres menor de edad")


