#Fecha: 2026-06-21
#Autor: PIERO GARCIA OLIVO
#Tema: bucles

# Se ingresa un número entero positivo entre 1 y 10.
#  Si el número ingresado es 5, se debe realizar este proceso: 1 x 2 x 3 x 4 x 5, si es número es 6, 
# se multiplica 1 x 2 x 3 x 4 x 5 x 6, etc. 
# El proceso se repite hasta que el número ingresado sea 0.

while True:
    aux = input("Ingrese un número entre 1 y 10 (o 0 para salir): ")
    if not aux.isdigit():
        print("Entrada no válida.")
        continue
    numero = int(aux)
    if numero == 0:
        print("Programa finalizado.")
        break
    
    if 1 <= numero <= 10:
        factorial = 1
        texto_proceso = "" 
        
        for i in range(1, numero + 1):
            factorial *= i
          
            if i == 1:
                texto_proceso = str(i)
            else:
                texto_proceso = texto_proceso + " x " + str(i)
        
        print(f"Proceso: {texto_proceso} = {factorial}")
    else:
        print("Por favor, ingrese un número entre 1 y 10.")