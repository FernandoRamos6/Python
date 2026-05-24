
#Repetir una palabra: Pide al usuario que ingrese una palabra y muéstrala 10 veces. 
palabra = input("Ingrese una palabra: ") 
for i in range(10):
    print(palabra)


#Contar años: Pregunta al usuario su edad y muestra todos los años que ha cumplido, desde 1 hasta su edad. 
edad = int(input("Cual es tu edad: "))
for i in range(1, edad + 1):
    print(f"Has cumplido, {i} años")


#Números impares: Pide al usuario un número entero positivo y muestra todos los números impares desde 1 hasta ese número. 
num = int(input("Ingresa un numero entero: "))
for x in range(1, num + 1):     #recorre desde 1 hasta el número ingresado.
    if x % 2 != 0:      #verifica si el número es impar.
        print(x)


#Cuenta atrás: Pide al usuario un número entero positivo y muestra una cuenta atrás desde ese número hasta cero, separados por comas.
num = int(input("Ingrese un numero entero: "))
cuenta_atras = [str(x) for x in range(num, -1, -1)]
print(", ".join(cuenta_atras))
    


#Tabla de multiplicar: Muestra la tabla de multiplicar del 1 al 10. 
for i in range(1, 11):  # Número base de la tabla (del 1 al 10)
    print(f"\nTabla del {i}:")
    for j in range(1, 11):  # Multiplicadores del 1 al 10
        resultado = i * j
        print(f"{i} x {j} = {resultado}")

'''
Sumatoria: Calcula y muestra la sumatoria de todos los números desde 0 hasta 100. 
'''