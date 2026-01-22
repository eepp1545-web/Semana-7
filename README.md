## Descripción general
El presente programa fue desarrollado en Python como ejercicio práctico de Programación Orientada a Objetos. Su objetivo principal es demostrar el uso correcto del constructor (`__init__`) y del destructor (`__del__`) dentro de una arquitectura organizada por capas.
La aplicación simula un sistema sencillo de registro de información en un archivo de texto, permitiendo crear objetos, manejar su estado interno y liberar recursos utilizados durante la ejecución del programa.

## Cómo ejecutar el programa
Para ejecutar la aplicación, se debe abrir una terminal en la carpeta principal del proyecto y ejecutar el archivo principal con el siguiente comando: python main.py

## Evidencia del uso de init y del
El método __init__ se emplea en la clase principal del sistema para inicializar los atributos del objeto y preparar el recurso necesario (archivo de registro) al momento de su creación.
Por su parte, el método __del__ se utiliza para realizar la limpieza del recurso cuando el objeto deja de existir, cerrando el archivo y mostrando un mensaje que confirma dicha acción.
