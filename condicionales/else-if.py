# Las condicionales else-if nos permiten ejecutar diferentes bloques de código dependiendo de múltiples condiciones. La estructura básica de una condicional else-if es la siguiente:
# if condición1:
#     # Código a ejecutar si la condición1 es verdadera
# elif condición2:
#     # Código a ejecutar si la condición2 es verdadera
# else:
#     # Código a ejecutar si ninguna de las condiciones es verdadera 

# Ejemplo de uso de else-if

nota = 85
if nota >= 90:
    print("Excelente")
elif nota >= 80:
    print("Muy bien")
elif nota >= 70:
    print("Bien")
elif nota >= 60:
    print("Suficiente")
else:
    print("Insuficiente")
    
