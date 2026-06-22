#Fecha: 2026-06-20
#Autor: PIERO GARCIA OLIVO
#Tema: Repaso cadenas de caracteres

cad = "Esta_es_una_cadena_de_caracteres"

#indices
print("el valor posicion 6:" , cad[5])
print("el caracter encontrado despues de la op. mat" , cad[12-3])

#slicing de caracteres
print(cad[0:3])# resuultado = 'EST'
print(cad[2:5])# RESULTADO 'TA_'

#secuencias de escape
print()
print("este es un salto de li\nnea\n\nEsmeraldas junio2026\n")

#equivale en codigo de linea 17
#print("este es un salto de li")
#rint("nea")
#print("esmerladas junio 2026 ")
#print()
print("\t\tejemplo de tabulacion \thola\n\"Pucese\"")

#invertir la cadena
cad = " Pucese"
i=0
j=len(cad)-1
while i < j:
    aux = cad[i]
    cad[i]= cad[j]
    cad[j]= aux
    i+=1
    j-=1
print("\cadena invertida%s" %(cad))