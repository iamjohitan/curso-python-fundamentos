# Una variable es un espacio en la memoria que se utiliza para almacenar datos. En Python, no es necesario declarar el tipo de variable, ya que el lenguaje es dinámico y puede inferir el tipo de dato automáticamente. Las variables se pueden asignar utilizando el operador de asignación (=). A continuación, se muestran algunos ejemplos de variables en Python:

nombre = 'Juan Perez' # String
edad = 25  # Integer
altura = 1.84 # Float
activo = True # Boolean

print(nombre)  # Imprime: Juan Perez
print(edad)    # Imprime: 25
print(altura)  # Imprime: 1.84
print(activo)  # Imprime: True
# También es posible cambiar el valor de una variable después de haberla asignado:
nombre = ' Maria Lopez' # Ahora nombre tiene un nuevo valor
print(nombre)  # Imprime: Maria Lopez
# Además, las variables pueden ser utilizadas para realizar operaciones. Por ejemplo:
suma = edad + 5  # Suma 5 a la variable edad
print(suma)  # Imprime: 30
# Es importante tener en cuenta que las variables deben seguir ciertas reglas de nomenclatura. Por ejemplo, no pueden comenzar con un número, no pueden contener espacios y no pueden ser palabras reservadas del lenguaje. Además, es recomendable utilizar nombres descriptivos para las variables para mejorar la legibilidad del código.
# Por ejemplo, en lugar de usar 'x' como nombre de variable, es mejor usar 'edad_usuario' para indicar claramente lo que representa la variable.
# En resumen, las variables son fundamentales en la programación, ya que permiten almacenar y manipular datos de manera eficiente. En Python, la flexibilidad de las variables facilita su uso y hace que el código sea más legible y fácil de mantener.

bienvenida = 'Hola, bienvenido a Python' # String
print(bienvenida + nombre)  # Imprime: Hola, bienvenido a Python Maria Lopez
# También es posible utilizar variables para realizar operaciones con cadenas de texto. Por ejemplo, se puede concatenar la variable 'bienvenida' con la variable 'nombre' para crear un mensaje de bienvenida personalizado. En este caso, el resultado sería: "Hola, bienvenido a Python Maria Lopez".

despedida = f'Adiós, hasta luego {nombre}' # String
print(despedida)  # Imprime: Adiós, hasta luego Maria Lopez
# Otra forma de crear un mensaje personalizado es utilizando f-strings, que permiten insertar variables directamente dentro de una cadena de texto. En este caso, se crea una variable 'despedida' que contiene un mensaje de despedida personalizado utilizando la variable 'nombre'. El resultado sería: "Adiós, hasta luego Maria Lopez".
    
del despedida # Elimina la variable 'despedida' de la memoria

print('venido' in bienvenida)  # Imprime: True
# También es posible verificar si una subcadena está presente en una cadena de texto utilizando el operador 'in'. En este caso, se verifica si la palabra 'venido' está presente en la variable 'bienvenida'. El resultado sería: True, ya que la palabra 'venido' forma parte de la cadena de texto almacenada en la variable 'bienvenida'.   
                             
print('Hola' not in bienvenida)  # Imprime: False
# De manera similar, se puede verificar si una subcadena no está presente en una cadena de texto utilizando el operador 'not in'. En este caso, se verifica si la palabra 'Hola' no está presente en la variable 'bienvenida'. El resultado sería: False, ya que la palabra 'Hola' sí forma parte de la cadena de texto almacenada en la variable 'bienvenida'.