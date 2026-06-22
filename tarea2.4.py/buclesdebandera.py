#Fecha: 2026-06-21
#Autor: PIERO GARCIA OLIVO
#Tema: bucles

#Realice el proceso que encuentre la hipotenusa de un triángulo rectángulo. 
# Primero pida al usuario los 2 lados del triángulo, y luego haga el cálculo. 
# Pregunte al usuario si desea realizar otro cálculo. En este bucle use banderas (flags true o false) 
# para indicar el fin del programa.
# #Responda: Para este ejercicio fue necesario importar librerías? Cuál y para que la usó? 
#Se utilizó la librería math. La usé porque contiene la función math.sqrt(),
#  que es la forma más directa y básica en Python para calcular la raíz cuadrada

import math 

bandera = True  

while bandera:
    a = float(input("Ingrese el lado A: "))
    b = float(input("Ingrese el lado B: "))
    
    hipotenusa = math.sqrt(a**2 + b**2)
    
    print(f"La hipotenusa es: {hipotenusa}")
    
    
    opcion = input("¿Desea hacer otro cálculo? (si/no): ")
    
    if opcion == "no":
        bandera = False 
        print("Programa terminado.")