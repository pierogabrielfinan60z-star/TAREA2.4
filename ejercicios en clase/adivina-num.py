#Fecha: 2026-06-20
#Autor: PIERO GARCIA OLIVO
#Tema: Repaso cadenas de caracteres
oportunidades = 5
import random #libreria
num_ganador = random.randint(1,50)
contador = 0 
ganaste =False 

#print(f"el numero es:{numero_ganador}")
print("Adivina el numero correcto entre 1 y 75\n*********************************** \n")
while contador < oportunidades and not ganaste:
    print(f"Oportunidad # {contador +1}")
    aux= input("Cual es tu numero:")
    num=0
    if aux.isdigit():
        num= int(aux)
    else:
        continue
    if num < num_ganador:
        print("Debes ingresar un numero mas alto")
        print()
    elif num> num_ganador:
        print("debes ingresar un numero mas bajo")
        print()
    else:
        ganaste = True
        print()
    contador+=1

if ganaste:
    print("FELICIDADES GANASTE")
else:
    print("PERDISTE")