
# TAREA SEMANA 3
## Comparación entre Programación Tradicional y Programación Orientada a Objetos en Python

**Estudiante:** Carlos Gustavo Valverde Tacuri  
**Asignatura:** Programación Orientada a Objetos  
**Semana:** 3  
**Lenguaje de programación:** Python

## 1. Descripción del proyecto

El presente proyecto tiene como finalidad comparar dos enfoques de programación mediante el desarrollo de un pequeño sistema de gestión de mascotas.

Se implementaron dos programas que permiten registrar y mostrar información básica de una mascota, considerando los siguientes datos: nombre, especie y edad.

## 2. Programación Tradicional

El primer programa fue desarrollado utilizando variables y funciones, sin emplear clases ni objetos.

Se implementaron las siguientes funciones:

- registrar_mascota(): permite ingresar los datos de la mascota mediante el teclado.
- mostrar_informacion(): presenta los datos registrados de manera organizada.
- main(): coordina la ejecución del programa.

## 3. Programación Orientada a Objetos

El segundo programa fue desarrollado mediante el paradigma de Programación Orientada a Objetos (POO).

Se creó una clase denominada Mascota, que contiene los siguientes atributos:

- nombre
- especie
- edad

También se implementaron dos métodos:

- mostrar_informacion(): muestra las características de la mascota.
- hacer_sonido(): representa el sonido correspondiente a la especie.

Finalmente, se crearon dos objetos de la clase Mascota para demostrar el funcionamiento de los atributos y métodos.

## 4. Diferencias entre ambos enfoques

La Programación Tradicional organiza el código mediante funciones y variables, permitiendo desarrollar soluciones sencillas de manera directa.

Por otra parte, la Programación Orientada a Objetos permite organizar la información y los comportamientos dentro de clases y objetos. Esto facilita la reutilización del código, su mantenimiento y la ampliación de los programas.

En conclusión, ambos enfoques permiten resolver un mismo problema; sin embargo, la Programación Orientada a Objetos ofrece una estructura más organizada y flexible cuando se desarrollan sistemas que requieren administrar diferentes entidades y sus características.

## 5. Estructura del proyecto

```text
TAREA_SEMANA_3_POO/
│
├── programacion_tradicional/
│   └── tradicional.py
│
├── programacion_poo/
│   ├── main.py
│   └── mascota.py
│
└── README.md
```

## 6. Conclusión

El desarrollo de esta actividad permitió comprender las diferencias entre la Programación Tradicional y la Programación Orientada a Objetos, aplicando conocimientos de variables, funciones, clases, objetos, atributos y métodos mediante el lenguaje Python.
