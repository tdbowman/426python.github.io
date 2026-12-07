# Semana 2: Sintaxis y variables

## Descripción general

¡Te damos la bienvenida a la semana 2! Esta semana se apoya en lo que aprendiste en la semana 1: profundizamos en la sintaxis de Python y exploramos los distintos tipos de datos que ofrece. Aprenderás cómo interpreta Python tu código y cómo trabajar con números, texto y valores lógicos.

## Mira: variables y tipos de datos

:::{iframe} https://tdbowman.github.io/426python.github.io/videos/es-week02.html
:width: 100%
:label: week02-animation

**Animación de la semana 2 (1:14).** Nombres, valores y los tipos de datos que Python puede guardar. Observa el código a la izquierda y, a la derecha, lo que Python guarda e imprime. Puedes pausar cuando quieras.
:::

:::{dropdown} Versión en texto de la animación
**Escríbelo**

- Cuatro datos sobre un libro de nuestro catálogo, cada uno guardado en una variable. El nombre va a la izquierda y el valor a la derecha.

**Ejecútalo**

- La línea 1 asigna "Dune" a title. El texto entre comillas es una cadena, de tipo str.
- Un número entero, sin punto decimal, es un int.
- Un número con punto decimal es un float.
- True y False son booleanos, de tipo bool. Deben ir con mayúscula inicial.

**Se asigna**

- Alguien se lleva nuestro único ejemplar. En matemáticas, copies = copies - 1 es imposible. En Python, = significa "se asigna".
- Python calcula primero el lado derecho: copies - 1 es 1 - 1, que da 0. Luego guarda 0 en copies y reemplaza el valor anterior.
- Una comparación como copies > 0 produce un bool. La usamos para actualizar on_shelf.
- 0 > 0 es False, así que ahora on_shelf vale False.
- `print()` busca cada nombre y muestra su valor actual.

**Las mayúsculas importan**

- Ahora un cambio pequeño: una T mayúscula en Title.
- Python distingue mayúsculas de minúsculas. Title y title son nombres distintos, y en la memoria solo existe title.

**Idea clave:** una variable es un nombre para un valor. Lee = como "se asigna". Todo valor tiene un tipo (str, int, float, bool). Python calcula primero el lado derecho y luego guarda el resultado con el nombre de la izquierda.
:::

## Objetivos de aprendizaje

Al terminar esta semana, podrás:

- Comprender las reglas de indentación de Python y por qué importan
- Identificar y usar los cuatro tipos de datos básicos: enteros, números de punto flotante, cadenas y booleanos
- Consultar el tipo de cualquier variable con la función `type()`
- Hacer operaciones matemáticas respetando el orden de las operaciones
- Usar operadores de comparación para tomar decisiones
- Concatenar cadenas y convertir entre tipos de datos
- Escribir sentencias condicionales con if/elif/else
- Depurar errores comunes de sintaxis y de tipos

## Temas

1. **Fundamentos de la sintaxis de Python**
   - Reglas de indentación
   - Bloques de código
   - Errores de sintaxis comunes y cómo corregirlos

2. **Tipos de datos**
   - Enteros (int)
   - Números de punto flotante (float)
   - Cadenas (str)
   - Booleanos (bool)
   - Consulta y conversión de tipos

3. **Operaciones matemáticas**
   - Operadores aritméticos básicos (+, -, *, /)
   - Orden de las operaciones (jerarquía de operaciones)
   - Trabajar con tipos de datos mezclados

4. **Manipulación de cadenas**
   - Concatenación de cadenas
   - Combinar cadenas con otros tipos
   - Errores comunes con cadenas

5. **Lógica condicional**
   - Sentencias if/elif/else
   - Operadores de comparación (==, !=, >, <, >=, <=)
   - Control del flujo lógico

## Tareas de esta semana

```{note}
Todas las tareas se entregan en Canvas antes de las 11:59 p. m. de la fecha indicada
```

- **Ejercicio 2**: tipos de datos y operaciones con variables (se asigna esta semana)
- **Video de presentación**: se entrega esta semana (de la semana 1)
- **Ejercicio 1**: se entrega esta semana (de la semana 1)
- **Discusión semanal**: participa en el foro de discusión

## Lecturas

**Obligatorias:**
- Speight, A. (2020): capítulos 5-7
   - Parker, J. R. (2021): capítulo 1
  
**Complementarias (en inglés):**
- [Python Data Types - W3Schools](https://www.w3schools.com/python/python_datatypes.asp)
- [Python Operators - Real Python](https://realpython.com/python-operators-expressions/)
- [A Quick Tour of Python Language Syntax](https://jakevdp.github.io/WhirlwindTourOfPython/02-basic-python-syntax.html)

## Conceptos clave

```{important}
**Python es un lenguaje de tipado dinámico**: no tienes que declarar qué tipo de dato guarda una variable. ¡Python lo deduce solo! En esto es distinto de lenguajes como Java o C++.
```

### Por qué importan los tipos de datos

Cuando diseñas aplicaciones, a menudo esperas ciertos tipos de datos de los usuarios o de otras fuentes (bases de datos, archivos, etc.). Comprender los tipos de datos te ayuda a:

- Evitar errores en tus programas
- Hacer las operaciones correctas con tus datos
- Convertir datos de un formato a otro cuando haga falta
- Depurar problemas con más eficacia

## ¿Qué cambia esta semana?

La semana 1 te presentó las variables y los nombres básicos. Esta semana aprenderás:

- **CÓMO** interpreta Python tu código (reglas de sintaxis)
- **QUÉ** tipos de datos puedes guardar (tipos de datos)
- **POR QUÉ** mezclar tipos de datos puede causar errores
- **CUÁNDO** convertir de un tipo a otro

## Consejos para tener éxito

1. **Practica con los cuadernos interactivos**: ejecuta tú mismo cada ejemplo de código
2. **Experimenta con los errores**: intenta romper el código para entender los mensajes de error
3. **Usa type()** a menudo: comprueba de qué tipo son tus variables
4. **Comenta tu código**: explica qué hace cada sección
5. **Haz preguntas**: si algo te confunde, ¡publícalo en el foro de discusión!

## Errores comunes que debes evitar

```{warning}
**Cuidado con estos errores comunes:**
- Olvidar indentar los bloques de código
- Confundir `=` (asignación) con `==` (comparación)
- Intentar concatenar cadenas con números directamente
- Las mayúsculas importan: `myVar` ≠ `myvar` ≠ `MyVar`
```

## 🤖 Primero los fundamentos: la IA y esta semana

La IA casi nunca comete errores de sintaxis, pero sí errores de lógica. Leer los mensajes de error y comprender los tipos y los operadores es la forma de detectarlos. Los capítulos de esta semana terminan con una **comprobación de IA**.

## ¿Qué sigue?

Después de la semana 2 estarás listo para la semana 3, donde exploraremos:
- Operaciones más avanzadas con variables
- Entrada y salida del usuario
- Métodos y formato de cadenas
- Trabajar con varias variables

---

¡Empecemos con la [Sintaxis de Python](syntax.md)!
