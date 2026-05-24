"""
Escribí un programa que solicite al usuario ingresar la cantidad de kilómetros 
recorridos por una motocicleta y la cantidad de litros de combustible que consumió 
durante ese recorrido. Mostrar el consumo de combustible por kilómetro.
"""
print("Calcular rendimiento de combustible..")
km=int(input("Ingrese la cantidad de kilometros recorridos: "))
gas=float(input("Ingrese los litros que gasto: "))
rendimiento=km/gas
print("Su rendimiento es de: ",rendimiento)