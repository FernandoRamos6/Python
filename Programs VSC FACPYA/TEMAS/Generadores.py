#Su funcion es como una lista pero dara los resultados
#Uno por uno y la lista todos juntos

#Asi es como se haria en una lista

def generarPares(limite):
    num = 1
    
    lista = []
    while num<limite:
        lista.append(num*2)
        
        num = num + 1
    return (lista)
print(generarPares(10))

#Asi funciona el generador
def generarPares(limite):
    num = 1
    while num<limite:
        yield num * 2
        num = num + 1
devuelvePares=generarPares(10)

for i in generarPares:
    print(i)