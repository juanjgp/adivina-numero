from random import randint

nombre = input("¡Hola!. ¿Me puedes decir tu nombre, por favor?: ")

intentos = 8
numero_intentos = 0
numero_maquina = randint(1, 100)

print(f"Bueno {nombre}. He pensado un número entre el 1 y el 100 y tienes solo {intentos} intentos para adivinarlo.")

while intentos != 0:
    numero_usuario = int(input("¿Cuál crees que es el número?: "))
    if numero_usuario < 1 or numero_usuario > 100:
        print("Ese número no está permitido. Pierdes un intento.")
        intentos -= 1
        print(f"Te quedan {intentos} intentos")
        numero_intentos += 1
    elif numero_usuario < numero_maquina:
        print("Número incorrecto. El número que has elegido es MENOR al que he pensado.")
        intentos -= 1
        print(f"Te quedan {intentos} intentos")
        numero_intentos += 1
    elif numero_usuario > numero_maquina:
        print("Número incorrecto. El número que has elegido es MAYOR al que he pensado.")
        intentos -= 1
        print(f"Te quedan {intentos} intentos")
        numero_intentos += 1
    else:
        print(f"¡Número acertado {nombre}!. Era el {numero_maquina}. Te ha llevado {numero_intentos} intentos.")
        break

if intentos == 0:
    print(f"Te quedaste sin intentos {nombre}. ¡Has perdido!")
    input("Fin del programa. Pulsa ENTER para salir.")
else:
    input("Fin del programa. Pulsa ENTER para salir.")