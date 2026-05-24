"""Escribí un programa que solicite al usuario dos números 
y los almacene en dos variables. En otra variable, almacená
el resultado de la suma de esos dos números y luego mostrá 
ese resultado en pantalla.
A continuación, el programa debe solicitar al usuario que ingrese
un tercer número, el cual se debe almacenar en una nueva variable.
Por último, mostrá en pantalla el resultado de la multiplicación
de este nuevo número por el resultado de la suma anterior."""

'''
print("Calcula una suma y  multiplica")

num1= int(input("Ingrese un numero: "))
num2= int(input("Ingrese un segundo numero: "))
resultado1= num1+num2

print("El resultado de la suma es: ",resultado1)
    
num3= int(input("Ingrese el numero por multiplicar: "))
resultado2= resultado1*num3
print("El resultado es: ",resultado2)
'''

name = input("Hi, what's your name? ")  # Fuera del bucle para no repetir el nombre
print(f"Welcome, {name}")

# Convertir la opción a mayúsculas para evitar errores
option = input("¿Qué cálculo deseas hacer? \nSUMA \nRESTA \nMULTIPLICACION \nDIVISION \n> ").upper()

if option in ("SUMA", "RESTA", "MULTIPLICACION", "DIVISION"):
    num1 = int(input("Ingresa un primer valor: "))
    num2 = int(input("Ingresa un segundo valor: "))

    if option == "SUMA":
        resultado = num1 + num2
    elif option == "RESTA":
        resultado = num1 - num2
    elif option == "MULTIPLICACION":
        resultado = num1 * num2
    elif option == "DIVISION":
        if num2 == 0:
            print("No se puede dividir entre cero.")
            exit()
        resultado = num1 / num2

    print(f"El resultado es: {resultado}")
else:
    print("Elija una opción válida (SUMA, RESTA, MULTIPLICACION, DIVISION).")