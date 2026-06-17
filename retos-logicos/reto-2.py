# ==============================================================================
# EJERCICIO NIVEL INTERMEDIO: EVALUADOR DE AÑO BISIESTO
# Contexto de entrevista: Evalúa el uso preciso del operador de módulo (%) y la
# jerarquía de los operadores lógicos.
#
# PROBLEMA:
# Un año es bisiesto si es divisible por 4. Sin embargo, hay una excepción: 
# los años divisibles por 100 NO son bisiestos, a menos que también sean 
# divisibles por 400.
#
# TU TAREA:
# Escribe un programa donde definas una variable 'anio' y determines si es bisiesto.
# - Si es bisiesto, debe imprimir: "El año [número] es bisiesto".
# - Si no lo es, debe imprimir: "El año [número] no es bisiesto".
#
# Casos de prueba recomendados: 1900 (No), 2000 (Sí), 2026 (No), 2028 (Sí).
# ==============================================================================

# Código aquí abajo:

anio = int(input("Ingrese un año para verificar si es bisiesto: "))

if (anio % 4 == 0 and anio % 100 != 0) or (anio % 400 == 0):
    print(f"El año {anio} es bisiesto.")
else:
    print(f"El año {anio} no es bisiesto.")