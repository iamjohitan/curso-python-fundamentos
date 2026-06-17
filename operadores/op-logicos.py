#Los operadores logicos son símbolos que se utilizan para combinar expresiones booleanas en Python. Estos operadores nos permiten evaluar múltiples condiciones y obtener un resultado booleano (True o False) basado en la lógica de las expresiones. A continuación, se presentan los operadores lógicos más comunes en Python:

# AND (and): Se utiliza para combinar dos expresiones booleanas y devuelve True si ambas expresiones son verdaderas. Por ejemplo, True and True devuelve True, mientras que True and False devuelve False.
# OR (or): Se utiliza para combinar dos expresiones booleanas y devuelve True si al menos una de las expresiones es verdadera. Por ejemplo, True or False devuelve True, mientras que False or False devuelve False.
# NOT (not): Se utiliza para invertir el valor de una expresión booleana. Devuelve True si la expresión es falsa y False si la expresión es verdadera. Por ejemplo, not True devuelve False, mientras que not False devuelve True.

# Ejemplo de uso de operadores lógicos

# AND

edad = 25
tiene_licencia = True
puede_conducir = edad >= 18 and tiene_licencia
print("¿Puede conducir?", puede_conducir)  # Esto devolverá True, ya que la edad es mayor o igual a 18 y tiene licencia.


# OR

es_estudiante = True
es_empleado = False
tiene_descuento = es_estudiante or es_empleado
print("¿Tiene descuento?", tiene_descuento)  # Esto devolverá True, ya que es estudiante.


# NOT

es_dia = True
es_noche = not es_dia
print("¿Es de noche?", es_noche)  # Esto devolverá False, ya que es_dia es True y not True es False.

