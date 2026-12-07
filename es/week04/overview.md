# Semana 4: Funciones

## Descripción general

¡Te damos la bienvenida a la semana 4! Las funciones son uno de los conceptos más importantes de la programación. Te permiten organizar el código en bloques reutilizables, y así tus programas son más eficientes, legibles y fáciles de mantener.

## Mira: funciones, print frente a return

:::{iframe} https://tdbowman.github.io/426python.github.io/videos/es-week04.html
:width: 100%
:label: week04-animation

**Animación de la semana 4 (1:18).** Por qué una función que muestra la respuesta correcta puede no devolver nada. Observa el código a la izquierda y, a la derecha, lo que Python guarda e imprime. Puedes pausar cuando quieras.
:::

:::{dropdown} Versión en texto de la animación
**Defínela**

- def define una función: un conjunto de pasos con nombre que puedes reutilizar. days es un parámetro, un marcador para el valor que le pasamos.
- Ejecutar la línea def no calcula nada. Python solo guarda la función con el nombre late_fee, lista para llamarla.

**Llámala**

- Ahora la llamamos para un libro con 6 días de retraso, guardamos la respuesta en fee e imprimimos un mensaje.
- La línea 4 llama a `late_fee(6)`. Python entra en la función y days pasa a valer 6. days es local: solo existe dentro de la función.
- La línea 2 imprime 1.5. Parece que funcionó…
- …pero `print()` solo pone un valor en la pantalla. La función no tiene return, así que devuelve None, y None es lo que recibe fee.
- Por eso el mensaje dice None. Es la clásica confusión entre print y return.

**Devuélvela**

- La solución: cambia print por return. return envía el valor de vuelta a la línea que llamó a la función.
- Ejecuta otra vez. La línea 4 llama a `late_fee(6)` y days vale 6.
- La línea 2 calcula 6 * 0.25 y devuelve 1.5. No se imprime nada: el valor viaja de vuelta a la línea 4.
- Ahora fee vale 1.5. Y days ya no existe: las variables locales desaparecen cuando la función termina.
- El mensaje muestra la multa real, y fee queda lista para usarse otra vez más adelante.

**Idea clave:** `print()` muestra un valor; return lo devuelve. Si necesitas la respuesta después (para guardarla, compararla o imprimirla en un mensaje), la función debe devolverla. Una función sin return devuelve None.
:::

## Objetivos de aprendizaje

Al terminar esta semana, podrás:

- Definir y llamar funciones
- Usar parámetros y argumentos
- Devolver valores desde las funciones
- Comprender el alcance (variables locales frente a globales)
- Escribir docstrings para las funciones
- Usar valores predeterminados en los parámetros
- Crear funciones que llaman a otras funciones
- Generar datos de prueba con el módulo `random`

## Temas

1. **Lo básico de las funciones**
   - ¿Qué son las funciones y por qué usarlas?
   - Definir funciones con `def`
   - Llamar funciones
   - Convenciones para nombrar funciones

2. **Parámetros y argumentos**
   - Parámetros posicionales
   - Argumentos con nombre (*keyword arguments*)
   - Valores predeterminados de los parámetros
   - Varios parámetros

3. **Valores de retorno**
   - La sentencia `return`
   - Devolver varios valores
   - Funciones sin return (None)

4. **Alcance**
   - Variables locales
   - Variables globales
   - Cuándo usar cada una

5. **Documentación**
   - Escribir docstrings
   - Usar la función `help()`
   - Documentación profesional de las funciones

## Tareas de esta semana

```{note}
Todas las tareas se entregan en Canvas antes de las 11:59 p. m. de la fecha indicada
```

- **Tarea 1**: procesamiento de datos con funciones (se asigna esta semana y se entrega el viernes de la semana 6). La nueva sección *Crear datos de prueba con `random`* del capítulo de esta semana muestra cómo generar la lista de temperaturas que pide.
- **Discusión semanal**: participa en el foro

## Lecturas

**Obligatorias:**
- Speight: capítulo 11
   - Parker, J. R. (2021): capítulo 4
   - Repasa los materiales del curso sobre funciones

**Recomendadas (en inglés):**
- [W3Schools - Python Functions Tutorial](https://www.w3schools.com/python/python_functions.asp)
- [Real Python - Defining Functions](https://realpython.com/defining-your-own-python-function/)
- [Geeks for Geeks - User-Defined Functions](https://www.geeksforgeeks.org/python/python-user-defined-functions/)

## Conceptos clave

```{important}
**Las funciones son bloques de código reutilizables.** Escríbelos una vez y úsalos muchas veces. Así sigues el principio DRY: **Don't Repeat Yourself** (no te repitas).
```

### Por qué importan las funciones

- **Organización**: dividen los problemas complejos en piezas más pequeñas
- **Reutilización**: escribes el código una vez y lo usas muchas veces
- **Pruebas**: es más fácil probar funciones pequeñas y enfocadas
- **Mantenimiento**: un cambio en un solo lugar afecta todos los usos
- **Colaboración**: cada integrante del equipo puede trabajar en funciones distintas

## Lo que vas a construir

Esta semana vas a crear:
- Funciones de calculadora
- Funciones de validación
- Funciones de procesamiento de datos
- Funciones de utilidad para tareas comunes

## Consejos para tener éxito

1. **Empieza por lo sencillo**: comienza con funciones sin parámetros
2. **Ponles nombres claros**: el nombre de una función debe describir lo que hace
3. **Una sola tarea**: cada función debe hacer bien una sola cosa
4. **Documenta**: escribe siempre docstrings
5. **Prueba**: ensaya tus funciones con distintos valores de entrada

---

¡Empecemos con [Lo básico de las funciones](functions-basics.md)!

## 🤖 Primero los fundamentos: la IA y esta semana

La IA escribe funciones completas a partir de una sola oración. Los parámetros, los valores de retorno y los casos límite son la forma de comprobar si funcionan. Los capítulos de esta semana terminan con una **comprobación de IA**.

