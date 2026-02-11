# Paso 1: Solicitar al usuario que ingrese la edad del cliente

#edad = int(input("Por favor, ingrese la edad del cliente: "))

# Paso 2: Verificar si la edad ingresada cumple con el requisito para ingresar a la discoteca

#permitido = True if edad >= 18 else False

# Paso 3: Mostrar al usuario si su cliente puede o no ingresar a la discoteca

edad = 1

while edad != 0:
    
    edad = int(input("""Ingrese la edad del cliente: 
ó Ingrese 0 para salir: """))

    permitido = True if edad >= 18 else False
    
    if permitido:
        print("Puedes ingresar")
    elif edad == 0:
        break   
    else:
        print("No puedes ingresar")


