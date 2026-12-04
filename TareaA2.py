import random 

print("Piedra, papel o tijera")
print("1 = Piedra")
print("2 = Papel")
print("3 = tijera")

Jugador = int(input("Elige una opcion: "))

pc = int(random.random()*3) +1

print("PC eligio:",pc) 
