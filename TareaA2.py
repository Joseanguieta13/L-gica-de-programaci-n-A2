#Proyecto con valor de innovacion "sistema de puntuacion" permite llevar un registro de las victorias del jugador y la computadora.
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

        import random

print("Piedra, papel o tijera")
print("1 = Piedra")
print("2 = Papel")
print("3 = Tijera")

puntos_jugador = 0
puntos_pc = 0

while True:

    Jugador = int(input("Elige una opcion: "))

    pc = int(random.random()*3) + 1

    print("PC eligio:", pc)

    if Jugador == pc:
        print("¡Empate!")

    elif ((Jugador == 1 and pc == 3) or
          (Jugador == 2 and pc == 1) or
          (Jugador == 3 and pc == 2)):

        print("¡Ganaste!")
        puntos_jugador = puntos_jugador + 1

    else:
        print("¡Perdiste!")
        puntos_pc = puntos_pc + 1

    print("----------------------")
    print("MARCADOR")
    print("Jugador:", puntos_jugador)
    print("Computadora:", puntos_pc)
    print("----------------------")

    repetir = input("¿Jugar de nuevo? (S/N): ")

    if repetir == "N" or repetir == "n":
        break

print("\nRESULTADO FINAL")
print("Puntos del jugador:", puntos_jugador)
print("Puntos de la computadora:", puntos_pc)

if puntos_jugador > puntos_pc:
    print("¡FELICIDADES, GANASTE EL JUEGO!")
elif puntos_pc > puntos_jugador:
    print("¡LA COMPUTADORA GANO EL JUEGO!")
else:
    print("¡EL JUEGO TERMINO EN EMPATE!")  
