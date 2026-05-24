
#Escribí un programa que solicite al usuario ingresar tres números para luego mostrarle el promedio de los tres.

prom1= float(input("Ingrese su promedio: "))
prom2= float(input("Ingrese su promedio: "))
prom3= float(input("Ingrese su promedio: ")) 

promedio=(prom1+prom2+prom3)/3
print("El promedio es: ", promedio)


suma=0

for i in range(1, 4):
    numero=float(input("Ingrese el promedio: "))
    suma += numero
promedio= suma/3
print("El promedio es: ", promedio)


#a += b es simplemente una forma rápida de escribir a = a + b




mensaje = "Hola"
mensaje += " mundo"
print(mensaje)  # Resultado: Hola mundo



x = 5
x += 3  # Esto es igual a: x = x + 3
print(x)  # Resultado: 8
