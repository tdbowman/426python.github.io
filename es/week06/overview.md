# Semana 6: Listas y tuplas

## Descripción general

¡Te damos la bienvenida a la semana 6! Las listas y las tuplas son estructuras de datos fundamentales de Python. Te permiten guardar colecciones de datos y trabajar con ellas de forma eficiente.

## Mira: listas y tuplas

:::{iframe} https://tdbowman.github.io/426python.github.io/videos/es-week06.html
:width: 100%
:label: week06-animation

**Animación de la semana 6 (1:16).** Colecciones que puedes cambiar y colecciones que no. Observa el código a la izquierda y, a la derecha, lo que Python guarda e imprime. Puedes pausar cuando quieras.
:::

:::{dropdown} Versión en texto de la animación
**Las listas cambian**

- Una lista guarda elementos en orden, entre corchetes.
- Ahora titles se refiere a una lista de dos cadenas.
- Las listas son mutables: puedes cambiarlas después de crearlas. `.append()` agrega un elemento al final.
- La misma lista, ahora con tres elementos.

**Ordénala**

- Ordenemos los títulos y guardemos el resultado en ranked.
- titles ya está ordenada, ¡pero ranked vale None! `.sort()` cambia la lista en su lugar y devuelve None.
- Es la misma trampa que print frente a return en la semana 4: si no hay valor de retorno, hay None.
- `sorted()` es distinto: deja intacta la original y devuelve una lista nueva ordenada.
- Ahora ranked guarda la copia ordenada, y titles conserva su orden original.

**Las tuplas no cambian**

- Una tupla usa paréntesis. Las tuplas son inmutables: una vez creadas, no pueden cambiar. Sirven para un registro fijo, como el nombre y el código postal de una sucursal.
- Leerlas funciona igual que con una lista. Los índices empiezan en 0, así que `branch[0]` es el primer elemento.
- ¿Pero qué pasa si intentamos cambiar un elemento?
- Python se niega. Para eso sirve una tupla: el registro se queda exactamente como se creó.

**Idea clave:** las listas son mutables; las tuplas, inmutables. Cambia una lista en su lugar con métodos como `.append()` y `.sort()`, que devuelven None. Usa `sorted()` para obtener una lista nueva, y una tupla para un registro que no debe cambiar.
:::

## Objetivos de aprendizaje

Al terminar esta semana, podrás:

- Crear y manipular listas
- Usar los métodos de listas (append, insert, remove, pop, etc.)
- Rebanar listas para extraer partes
- Ordenar e invertir listas
- Comprender cuándo las listas son mutables
- Crear y usar tuplas
- Saber cuándo usar tuplas o listas
- Combinar listas y tuplas con bucles
- Usar listas por comprensión (introducción)

## Temas

1. **Lo básico de las listas**
   - Crear listas
   - Acceder a los elementos (índices)
   - Rebanar listas
   - Mutabilidad de las listas

2. **Métodos de listas**
   - Agregar: `append()`, `insert()`, `extend()`
   - Quitar: `remove()`, `pop()`, `clear()`
   - Organizar: `sort()`, `reverse()`
   - Buscar: `index()`, `count()`

3. **Trabajar con listas**
   - Recorrer listas con bucles
   - Listas por comprensión
   - Listas anidadas
   - Copiar listas (copia superficial frente a copia profunda)

4. **Tuplas**
   - Crear tuplas
   - Inmutabilidad de las tuplas
   - Desempaquetado de tuplas
   - Cuándo usar tuplas o listas

5. **Aplicaciones prácticas**
   - Guardar datos relacionados
   - Procesar colecciones
   - Manejar datos ordenados
   - Devolver varios valores desde una función

## Tareas de esta semana

```{note}
Todas las tareas se entregan en Canvas antes de las 11:59 p. m. de la fecha indicada
```

- **Ejercicio 4**: se entrega el lunes (de la semana 5)
- **Tarea 1**: se entrega el viernes de esta semana (procesamiento de datos con funciones)
- **Discusión semanal**: participa en el foro

## Lecturas

**Obligatorias:**
- Mastrodomenico, R. (2022): capítulos 7 y 8
   - Parker: capítulo 3
   - Speight: capítulo 8
   - Repasa los materiales del curso

**Recomendadas (en inglés):**
- [W3Schools - Python Lists](https://www.w3schools.com/python/python_lists.asp)
- [W3Schools - Python Tuples](https://www.w3schools.com/python/python_tuples.asp)
- [Real Python - Lists and Tuples](https://realpython.com/python-lists-tuples/)

## Conceptos clave

```{important}
**Las listas son mutables** (se pueden cambiar).  
**Las tuplas son inmutables** (no se pueden cambiar).  

Usa listas cuando necesites modificar los datos.  
Usa tuplas cuando los datos no deban cambiar.
```

### Listas frente a tuplas

**Listas:**
- Mutables: puedes agregar, quitar y cambiar elementos
- Corchetes: `[1, 2, 3]`
- Ocupan más memoria y son algo más lentas
- Úsalas para colecciones que cambian

**Tuplas:**
- Inmutables: no se pueden cambiar después de crearlas
- Paréntesis: `(1, 2, 3)`
- Ocupan menos memoria y son algo más rápidas
- Úsalas para datos fijos, valores de retorno de funciones y claves de diccionario

## Lo que vas a construir

Esta semana crearás programas que:
- Manejan listas de compras
- Procesan calificaciones de estudiantes
- Organizan colecciones de datos
- Llevan un inventario
- Analizan secuencias

## Consejos para tener éxito

1. **Practica con los índices**: ¡recuerda que empiezan en 0!
2. **Prueba los métodos**: experimenta con cada método de listas
3. **Usa bucles**: las listas y los bucles funcionan muy bien juntos
4. **Comprende la mutabilidad**: sabe cuándo los cambios afectan a la original
5. **Elige con cuidado**: escoge listas o tuplas según lo que necesites

---

¡Empecemos con [Lo básico de las listas](lists-basics.md)!

## 🤖 Primero los fundamentos: la IA y esta semana

El código de listas que escribe la IA suele funcionar. Saber la diferencia entre una copia y un segundo nombre para la misma lista es la forma de detectar las veces en que no funciona. Los capítulos de esta semana terminan con una **comprobación de IA**.

