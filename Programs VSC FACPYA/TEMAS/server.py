from sre_constants import RANGE_UNI_IGNORE


tupla = 10, 20, 30, 40

try:
    print([4])
except IndexError:
    print('elemento fuera de rangp')
except Exception:
    print('excepcion determinada')


import random 
lista = [random.randrange(1,16) for valor in range(20)]
diferentes = set(lista)
print(diferentes)