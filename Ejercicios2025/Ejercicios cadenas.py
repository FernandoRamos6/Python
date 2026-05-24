#Escribir un programa que pregunte al usuario por el número 
# de horas trabajadas y el coste por hora. Después debe mostrar
# por pantalla la paga que le corresponde.
"""
precio_hora = float(input("Cuanto ganas por hora: "))
horas_trabajadas = int(input("Ingresa las horas que trabajaste: "))
pago = precio_hora * horas_trabajadas
print(f"Tu paga es de: ${pago} pesos. ")

"""
#Escribir un programa que pida al usuario su peso (en kg) y estatura (en metros), 
# calcule el índice de masa corporal y lo almacene en una variable, y muestre por 
# pantalla la frase Tu índice de masa corporal es <imc> donde <imc> es el índice de 
# masa corporal calculado redondeado con dos decimales.
# Solicitar peso y estatura al usuario
peso = float(input("Ingresa tu peso en kilogramos: "))
estatura = float(input("Ingresa tu estatura en metros: "))

# Calcular el índice de masa corporal (IMC)
imc = peso / (estatura ** 2)

# Redondear el IMC a 2 decimales
imc = round(imc, 2)

# Mostrar el resultado
print(f"Tu índice de masa corporal es {imc}")


