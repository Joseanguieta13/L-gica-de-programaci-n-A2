import random 

print("Piedra, papel o tijera")
print("1 = Piedra")
print("2 = Papel")
print("3 = tijera")

while True:

        Jugador = int(input("Elige una opcion: "))

        pc = int(random.random()*3) +1

        print("PC eligio:",pc) 

        if Jugador == pc:
            print("¡Empate!")

        elif ((Jugador == 1 and pc == 3) or
            (Jugador == 2 and pc == 1) or
            (Jugador == 3 and pc == 2)):
            print("¡ganaste!")

        else:
            print("¡perdiste!")

        repetir = input("¿Jugar de nuevo? (S/N): ")

        if repetir == "N" or repetir == "n":
            break  
