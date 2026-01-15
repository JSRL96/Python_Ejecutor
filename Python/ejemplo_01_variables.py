# Este fichero esta compuesto de la leccion de variables en python

my_first_variable = "Hola, soy una variable en Python"
my_first_int_variable = 100
my_first_bool_varaible = True
my_first_float_variable = 3.14


# esto es una impresion de todas las variables credas, uasando la ","para separar los diferentes datos que vamos a imprimir en pantalla.
# Llamada concatennacion de variables en python
print(my_first_int_variable, my_first_variable, my_first_bool_varaible, my_first_float_variable) 

# Ahora convertimos la variable de cadena de texto a entero
my_int_str_int_variable = 42
print("El valor de la varaible es: ", my_int_str_int_variable)
str_varaible = str(my_int_str_int_variable)  # Convertir entero a cadena de texto
print("El valor de la variable convertida es:", str_varaible)
print("El tipo de dato de la variable convertida es:", type(str_varaible)) # Imprimirá el tipo de dato de la variable convertida.

# Ejemplos de comoo no usar el type() en python
print(type(print("Hola Mundo"))) # Esto imprimirá: <class 'NoneType'>, poroque la funcion print no devuelve ningun valor.

# Algunas funciones precargadas en el sistema de python
# len() - devuelve la longitud de una cadena de texto o lista
print(len(my_first_variable))

# Valirables en una sola linea
verdura, fruta, animal, edad, name, lastname = "Lechuga", "Manzana", "Perro", 25, "Joan", "Rojas" # ¡NO ES RECOMENDABLE DEFINIR MUCHAS VARIAVLES EN UNA SOLA LINEA!.
# No afecta el orden de las variables en la impresion, ya que se definieron en una linea previamente. 
print(verdura, fruta, animal, edad, name, lastname) # Imprime las variables en el orden definido.
print( edad, name, lastname, verdura, fruta, animal) # Imprime las variables en un orden diferente al definido. 

# Ejemplo de concatenacion de variables en python
print ("Me llamo :", name, lastname, "mi verdura favorita es la :", verdura, "mi fruta favorita es la:", fruta, "mi mascota es un:", animal, "y tengo la edad de:", edad)


# Manejo de inputs en pthon
# Ejemplo, emplenado los inputs uansdo el print en python, que vienen a ser entradas de datos por parte del usuario.
print(input("Como te llamas?: "))

# Ejemplo, emplenado los inputs uansdos como varialbes en python, que vienen a ser entradas de datos por parte del usuario.
names = input("Como se llama tu nombre? : ")
print("mi name is:", names)

