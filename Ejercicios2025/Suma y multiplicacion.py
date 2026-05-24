"""Escribí un programa que solicite al usuario dos números 
y los almacene en dos variables. En otra variable, almacená
el resultado de la suma de esos dos números y luego mostrá 
ese resultado en pantalla.
A continuación, el programa debe solicitar al usuario que ingrese
un tercer número, el cual se debe almacenar en una nueva variable.
Por último, mostrá en pantalla el resultado de la multiplicación
de este nuevo número por el resultado de la suma anterior."""


print("Calcula una suma y  multiplica")

num1= int(input("Ingrese un numero: "))
num2= int(input("Ingrese un segundo numero: "))
resultado1= num1+num2

print("El resultado de la suma es: ",resultado1)
    
num3= int(input("Ingrese el numero por multiplicar: "))
resultado2= resultado1*num3
print("El resultado es: ",resultado2)


