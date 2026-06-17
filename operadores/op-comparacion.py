# Los operadores de comparación son símbolos que se utilizan para comparar valores en Python. Estos operadores nos permiten evaluar relaciones entre dos valores y devolver un resultado booleano (True o False). A continuación, se presentan los operadores de comparación más comunes en Python:  

# Igual a (==): Se utiliza para verificar si dos valores son iguales. Por ejemplo, 5 == 5 devuelve True.
# Diferente de (!=): Se utiliza para verificar si dos valores son diferentes. Por ejemplo, 5 != 3 devuelve True.
# Mayor que (>): Se utiliza para verificar si un valor es mayor que otro. Por ejemplo, 10 > 5 devuelve True.
# Menor que (<): Se utiliza para verificar si un valor es menor que otro. Por ejemplo, 3 < 7 devuelve True.
# Mayor o igual que (>=): Se utiliza para verificar si un valor es mayor o igual que otro. Por ejemplo, 8 >= 8 devuelve True.
# Menor o igual que (<=): Se utiliza para verificar si un valor es menor o igual que otro. Por ejemplo, 4 <= 6 devuelve True.


igual_a = 5 == 5
diferente_de = 5 != 3
mayor_que = 10 > 5
menor_que = 3 < 7
mayor_o_igual_que = 8 >= 8
menor_o_igual_que = 4 <= 6

print("Igual a:", igual_a)
print("Diferente de:", diferente_de)
print("Mayor que:", mayor_que)
print("Menor que:", menor_que)
print("Mayor o igual que:", mayor_o_igual_que)
print("Menor o igual que:", menor_o_igual_que)

# Tambien podemos utilizar los operadores de comparación para comparar cadenas de texto (strings) y otros tipos de datos. Por ejemplo:
cadena1 = "Hola"
cadena2 = "Mundo"
comparacion_cadenas = cadena1 == cadena2
print("Comparación de cadenas:", comparacion_cadenas)  # Esto devolverá False, ya que "Hola" y "Mundo" no son iguales.