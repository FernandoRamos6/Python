
#Se importa el modulo y para usarlo se debe escriber (modulo.propiedad) y los datos.
#Es la manera normal en la que escoges las funciones del modulo que quieres usar. (puede ahorrar memoria).
'''
import crear_modulo
crear_modulo.sumar(10,90)
crear_modulo.multiplicar(5,5)'''

#Permite usar partes mas grandes de todo el modulo si solo se usara una parte.
#Evita tener que estar tecleando a cada rato el nombre del modulo.
#No reconocera otra de las funciones del modulo que no este seleccionada.
'''
from crear_modulo import restar
restar(10,65)'''



#Parar usar todo el codigo de un modulo (Consume mucha memoria si el modulo es muy grande).
#No deben seleccionarse las funciones.

from crear_modulo import *
sumar(20,20)
restar(50,50)
multiplicar(5,4)

