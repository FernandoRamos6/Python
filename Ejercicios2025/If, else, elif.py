#Escribí un programa que solicite al usuario el 
# ingreso de dos números diferentes y muestre en 
# pantalla al mayor de los dos.

'''
num1 = int(input("Ingresa un numero: "))
num2 = int(input("Ingresa otro numero: "))
if num1 != num2: #Verificar que los numeros sean distintos
    if num1 > num2:
        print (f"El mayor es: {num1}")
    else:
        print(f"El mayor es: {num2}")

while num1 == num2:
    print("Elige numeros diferentes..")
    break

'''
#Escribí un programa que solicite al usuario una letra y, si es una vocal, 
# muestre el mensaje “Es vocal”. Verificar si el usuario ingresó un string 
# de más de un carácter y, en ese caso, informarle que no se puede procesar el dato.

letra = input("Ingresa una letra para saber si es vocal: ").lower() #lower para que entre una letra monuscula y no de error

if len(letra) > 1:
    print("Ingrese una sola letra...")
else:
    if letra in ('a', 'e', 'i', 'o', 'u'):      #in para buscar dentro de un lugar
        print("Su letra es una vocal")
    else:
        print("Su letra no es vocal")
