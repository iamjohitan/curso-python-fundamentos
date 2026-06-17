# ==============================================================================
# EJERCICIO NIVEL FÁCIL: EL VALIDADOR DE ACCESO
# Contexto de entrevista: Evalúa cómo interactúan múltiples condiciones 
# simultáneas usando operadores lógicos (and, or) y condicionales.
#
# PROBLEMA:
# Imagina que estás programando el sistema de acceso para un club nocturno. 
# Para que una persona pueda ingresar, se deben cumplir las siguientes condiciones:
#   1. Debe ser mayor de edad (18 años o más).
#   2. Debe tener una entrada válida (un valor booleano True o False, o 's'/'n').
#   3. O, si es menor de edad o no tiene entrada, puede ingresar únicamente si 
#      viene acompañado por un adulto que sí tenga una entrada válida.
#
# TU TAREA:
# Define las variables necesarias (por ejemplo: edad_cliente, tiene_entrada, 
# viene_con_adulto_con_entrada) y escribe el flujo condicional que imprima 
# "Acceso Concedido" o "Acceso Denegado" según corresponda.
# ==============================================================================

# Código aquí abajo:

print('Bienvenid@ a The Last Night')

edad_cliente = int(input('Ingrese su Edad: '))
tiene_entrada = input('¿Tiene entrada? (s/n): ')


if edad_cliente >= 18 and tiene_entrada == 's':
    print('¡Bienvenid@ a The Last Night!')
    print('Tiene Acceso.')
else:
    viene_con_adulto_con_entrada = input('¿Viene con un adulto que tiene entrada? (s/n): ')
    if viene_con_adulto_con_entrada == 's':
        print('¡Bienvenid@ a The Last Night!')
        print('Tiene Acceso.')
    else:
        print('Lo sentimos, no tiene acceso a The Last Night.')