#Escribí un programa que le solicite al usuario ingresar una fecha formada por 8 números, 
# donde los primeros dos representan el día, los siguientes dos el mes y los últimos cuatro 
# el año (DDMMAAAA). Este dato debe guardarse en una variable con tipo int (número entero). 
# Finalmente, mostrar al usuario la fecha con el formato DD / MM / AAAA.

fecha = int(input("Ingresa una fecha: DDMMAAAA: ")) #Solicta la entrada de datos
fechastr = str(fecha).zfill(8)  #Convertir numero a str para poder separarlo en partes
                                #Zfill rellena los huecos con 0 en los datos que le solicites
dia = fechastr[:2]          #Basado en los indices el 2 ya no lo cuenta
mes = fechastr[2:4]         #Igualmente el 4 tampoco lo cuenta
año = fechastr[4:]

print (f"Su fecha es: {dia}/{mes}/{año}")       #Se añaden con f string