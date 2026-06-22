#Fecha: 2026-06-21
#Autor: PIERO GARCIA OLIVO
#Tema: Condicionales anidada

#Escribir un algoritmo que pida al usuario un número entero comprendido entre 10 y 1000. 
# A continuación, muestre por pantalla si este número es par o impar o es cero. 
# Use condicionales anidadas (una condición dentro de otra). Use continue, cuando el número no esté en el rango solicitado. 
# El proceso se repite mientras el número ingresado por el usuario sea distinto de -1

while True:
    aux = input("Ingrese un número entre 10 y 1000 (o -1 para salir): ")
    
    if not aux.isdigit() and aux != "-1":
        print("Entrada no válida. Intente de nuevo.")
        continue
    num = int(aux)
    if num == -1:
        print("Fin del programa.")
        break
    if num >= 10 and num <= 1000:
        if num == 0:
            print("El número es cero.")
        else:
            if num % 2 == 0:
                print(f"El número {num} es par.")
            else:
                print(f"El número {num} es impar.")
    else:
        print("El número está fuera del rango permitido (10-1000).")
        continue