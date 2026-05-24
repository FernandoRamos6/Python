"""
Escribí un programa que solicite al usuario el ingreso de una temperatura 
en escala Fahrenheit (debe permitir decimales) y le muestre el equivalente en 
grados Celsius. La fórmula de conversión que se usa para este cálculo es: 
_Celsius = (5/9) * (Fahrenheit-32)_
"""

nombre=input("Hola como te llamas: ")
print()
print(f"Hola {nombre}. \nQuieres convertir farenheit a celsius? ")   #La \n es para dar un salto de linea   Usando F String
print()                                                               #print("Hola", nombre + ".\n¿Quieres convertir Fahrenheit a Celsius?") Esta es otra manera
respuesta=input("Si o No: ").upper()
print()
if respuesta == "SI":
    farenheit=float(input("Ingresa los grados farenheit: "))
    celsius=(5/9)*(farenheit - 32)

    print("El resultado es:",celsius)

elif respuesta == "NO":
    print("Saliendo de programa..")
else:
    print("Escribe una respuesta valida..")

