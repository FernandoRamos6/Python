nombre=input ("Hi, what your name? ")
option=0

print("")

while option != 3:
    print("Welcome",  nombre)
    print(" ")
    print("¿What do you want to do?")
    print("1. Greet")
    print("2. Say gooobye")
    print("3. Exit of the menu")
    print(" ")
    option= int(input("Select a option "))

    print(" ")

    if option == 1:
        print("Hello, nice to greet you")
    if option == 2:
        print("Good bye, see ya")
    if option == 3:
        print("Exiting of the program...")
    if option >=4:
        print ("Select a valid option")


