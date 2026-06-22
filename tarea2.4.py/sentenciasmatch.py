#Fecha: 2026-06-21
#Autor: PIERO GARCIA OLIVO
#Tema: Sentencia match

#1. Se ingresa por teclado un entero comprendido entre 1 y 12.
#  Cada número corresponde con un mes del año. Si es 1 se imprime 'Enero', si es 2 se imprime 'Febrero', etc

mes_numero = int(input("Ingrese un numero de mes (1-12): "))
match mes_numero:
    case 1:
        print("Enero")
    case 2:
        print("Febrero")
    case 3:
        print("Marzo")
    case 4:
        print("Abril")
    case 5:
        print("Mayo")
    case 6:
        print("Junio")
    case 7:
        print("Julio")
    case 8:
        print("Agosto")
    case 9:
        print("Septiembre")
    case 10:
        print("Octubre")
    case 11:
        print("Noviembre")
    case 12:
        print("Dicembre")
    case _:
        print("Numero no valido , debe estar entre 1 y 12.")