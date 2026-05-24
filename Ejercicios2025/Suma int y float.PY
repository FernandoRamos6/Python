#Escribí un programa que solicite al usuario ingresar un número 
#con decimales y almacenalo en una variable. 
# A continuación, el programa debe solicitar al usuario 
# que ingrese un número entero y guardarlo en otra variable. 
# En una tercera variable se deberá guardar el resultado de la suma
#  de los dos números ingresados por el usuario. Por último, 
# se debe mostrar en pantalla el texto “El resultado de la suma es 
# [suma]”, donde “[suma]” se reemplazará por el resultado de la operación.


print()
print("CALCULADORA DE DOS NUMEROS ENTERO Y DECIMAL")
print()
num1 = int (input (" Ingresa un numero entero: "))
num2 = float (input (" Ingresa un numero con decimal: "))
resultado = num1+num2

print(" El resultado de la suma es:",resultado)
