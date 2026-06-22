#Fecha: 2026-06-20
#Autor: PIERO GARCIA OLIVO
#Tema: Repaso cadenas de caracteres

#PIDA EL USUARIO Y CONTRASEÑA POR TECLADO
#EL USUARIO TIENE TRES INTENTOS PARA INGRESAR 
#EL USUARIO ADMINISTRADOR: DEFINIDO POR EL PROGRAMADOR
#TAMBIEN DEFINIDO POR EL PROGRAMADOR
#USE LA EVALUACION EN CORTOCIRCUITO
#USE BUCLE WHITE

USUARIO_CORRECTO = "piero"
PASSWORD_CORRECTO = "12345"

intentos = 3
contador = 0
accedido = False

print("Sistema de Inicio de Sesión ")

while contador < intentos and not accedido:
    print(f"\nIntento {contador + 1} de {intentos}")
    
    usuario_ingresado = input("Usuario: ")
    password_ingresado = input("Contraseña: ")
    
    if usuario_ingresado == USUARIO_CORRECTO and password_ingresado == PASSWORD_CORRECTO:
        accedido = True
    else:
        print("Credenciales incorrectas.")
        contador += 1

if accedido:
    print("\n¡Bienvenido al sistema!")
else:
    print("\nHas agotado tus intentos. Acceso denegado.")