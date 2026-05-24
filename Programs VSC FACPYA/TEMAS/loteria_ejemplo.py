import random

cartas=['rana', 'chalupa', 'botella', 'sol', 'pescado', 'cotorro']
random.shuffle(cartas)

for carta in cartas:
    print(carta)
    if input("Alguien gano? (s)i").upper == "s":
        print("Felicidades")
        break
else:
    print("Las cartas se han agotado, jueguen de nuevo")