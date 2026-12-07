# Semana 5: Bucles

## Descripción general

¡Te damos la bienvenida a la semana 5! Los bucles te permiten repetir código muchas veces: son esenciales para procesar colecciones de datos, automatizar tareas repetitivas y construir programas potentes.

## Mira: bucles y acumuladores

:::{iframe} https://tdbowman.github.io/426python.github.io/videos/es-week05.html
:width: 100%
:label: week05-animation

**Animación de la semana 5 (1:21).** Repetir los mismos pasos para cada elemento de una lista. Observa el código a la izquierda y, a la derecha, lo que Python guarda e imprime. Puedes pausar cuando quieras.
:::

:::{dropdown} Versión en texto de la animación
**Súmalos**

- Un registro de lectura: las páginas leídas en tres días. Un bucle for ejecuta la línea indentada una vez por cada elemento de la lista.
- total empieza en 0. Es un acumulador: va construyendo la respuesta mientras el bucle se ejecuta.
- Vuelta 1: p es el primer elemento, 40. total = total + p, así que 0 + 40 = 40.
- Vuelta 2: p es 12. 40 + 12 = 52.
- Vuelta 3: p es 25. 52 + 25 = 77.
- No quedan elementos, así que el bucle termina y Python pasa al print.

**Encuentra el mínimo**

- Ahora busquemos el día más lento, con el mismo patrón. Pero empezar fewest en 0 es una trampa.
- fewest empieza en 0.
- ¿40 < 0? No. ¿12 < 0? No. ¿25 < 0? No. La línea 5 nunca se ejecuta, así que fewest nunca cambia.
- ¡Ningún día tuvo 0 páginas! Python no dio ningún error, pero la respuesta está mal: el 0 les ganó a todos los valores reales antes de que empezara el bucle.

**Empieza con datos reales**

- La solución: empieza con un valor real de la lista. `pages[0]` es el primer elemento.
- fewest empieza en 40.
- La vuelta 1 compara 40 consigo mismo, así que no pasa nada. Vuelta 2: 12 < 40 es True, así que fewest pasa a ser 12.
- Vuelta 3: 25 no es menor, así que fewest sigue en 12. Ahora la respuesta es correcta.

**Idea clave:** un bucle repite los mismos pasos para cada elemento. Un acumulador lleva un resultado de una vuelta a la siguiente. Dale un valor inicial que no pueda ganar por accidente: 0 para un total, pero el primer elemento (no 0) para un mínimo o un máximo.
:::

## Objetivos de aprendizaje

Al terminar esta semana, podrás:

- Usar bucles `for` para recorrer secuencias
- Usar bucles `while` para repetir según una condición
- Saber cuándo usar cada tipo de bucle
- Usar `range()` para generar secuencias
- Controlar el flujo de un bucle con `break` y `continue`
- Anidar bucles dentro de otros bucles
- Combinar bucles con funciones

## Temas

1. **Bucles for**
   - Recorrer listas, cadenas y rangos
   - Variables del bucle
   - La función `range()`
   - Recorrer con índices usando `enumerate()`

2. **Bucles while**
   - Bucles basados en una condición
   - Evitar los bucles infinitos
   - Patrones comunes con while
   - Bucles para pedir datos al usuario

3. **Control de bucles**
   - `break`: sale del bucle antes de tiempo
   - `continue`: pasa a la siguiente vuelta
   - La cláusula `else` en los bucles

4. **Bucles anidados**
   - Bucles dentro de bucles
   - Procesar datos multidimensionales
   - Consideraciones de rendimiento

5. **Aplicaciones prácticas**
   - Procesar colecciones de datos
   - Acumular valores
   - Encontrar elementos
   - Validar la entrada

## Tareas de esta semana

```{note}
Todas las tareas se entregan en Canvas antes de las 11:59 p. m. de la fecha indicada
```

- **Ejercicio 4**: bucles (se asigna esta semana y se entrega el lunes de la semana 6)
- **Ejercicio 3**: se entrega esta semana (de la semana 3)
- **Discusión semanal**: participa en el foro

## Lecturas

**Obligatorias:**
- Speight: capítulos 9 y 10
   - Mastrodomenico, R. (2022): capítulo 11 (bucles)
   - Parker: capítulo 2
   - Repasa los materiales del curso sobre bucles

**Recomendadas (en inglés):**
- [W3Schools - Python For Loops](https://www.w3schools.com/python/python_for_loops.asp)
- [W3Schools - Python While Loops](https://www.w3schools.com/python/python_while_loops.asp)
- [Real Python - For Loops](https://realpython.com/python-for-loop/)

## Conceptos clave

```{important}
**Los bucles automatizan la repetición.** En lugar de escribir el mismo código 100 veces, escríbelo una vez en un bucle que se ejecute 100 veces.
```

### For frente a while

**Usa FOR cuando:**
- Sabes cuántas veces quieres repetir
- Recorres una colección
- Usas un contador o un rango

**Usa WHILE cuando:**
- Repites hasta que se cumpla una condición
- No sabes cuántas vueltas harán falta
- Pides datos al usuario hasta que sean válidos

## Lo que vas a construir

Esta semana crearás programas que:
- Procesan listas de datos
- Calculan totales y promedios
- Encuentran valores máximos y mínimos
- Validan la entrada del usuario una y otra vez
- Generan patrones y secuencias

## Consejos para tener éxito

1. **Empieza por lo sencillo**: bucles simples antes que anidados
2. **Prueba en pequeño**: usa conjuntos de datos pequeños mientras aprendes
3. **Cuidado con los bucles infinitos**: asegúrate de que las condiciones del while puedan volverse False
4. **Usa variables de bucle descriptivas**: no solo `i`, sino `student`, `item`, etc.
5. **Imprime información de depuración**: mira qué pasa en cada vuelta

---

¡Empecemos con los [Bucles for](for-loops.md)!

## 🤖 Primero los fundamentos: la IA y esta semana

La IA escribe bucles al instante, incluidos los errores de "uno de más o de menos" y los bucles que nunca terminan. Seguir un bucle a mano es la forma de detectarlos. Los capítulos de esta semana terminan con una **comprobación de IA**.

