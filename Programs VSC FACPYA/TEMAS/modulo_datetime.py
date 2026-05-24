import datetime
import time

#Creacion de hora especifica
hora = datetime.time(14,12,10)
print(f"el tipo de objeto de hora es {type(hora)}")
print(f"La hora es {hora}")
print(f"La hora de {hora} es {hora.hour}")
print(f"El minuto de {hora} es {hora.minute}")

#Fechas
fecha = datetime.date.today()
print(f"El tipo de objeto de la fecha es {type(fecha)}")
print(F"La fecha actual es {fecha}")

#Aritmetica de fechas..Estudiar