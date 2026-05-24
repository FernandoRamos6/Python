#Los modulos se pueden hacer definiendo funciones y variables para usarlos
#se usa import y el nombre con el archivo abierto.
option = 0
menu = ['1.Saludar', '2.Despedirse', '3.Salir de el programa']

for dato in menu:
    print(dato)
pass
option=int(input("Elija una opcion.. "))
if option == 1:
    print('Hola')