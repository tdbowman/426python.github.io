# Semana 9: archivos y análisis de datos

## Descripción general

¡Te damos la bienvenida a la semana 9! Manejar archivos permite que tus programas lean y escriban datos, y eso los hace verdaderamente útiles en las aplicaciones del mundo real.

## Mira: archivos

:::{iframe} https://tdbowman.github.io/426python.github.io/videos/es-week09.html
:width: 100%
:label: week09-animation

**Animación de la semana 9 (1:10).** Guardar datos para que sobrevivan a tu programa, y volver a leerlos. Observa el código a la izquierda y, a la derecha, lo que Python guarda e imprime. Puedes pausar cuando quieras.
:::

:::{dropdown} Versión en texto de la animación
**Escribe un archivo**

- `open()` se conecta a un archivo. "w" significa escribir. El bloque with cierra el archivo por ti cuando termina.
- "w" crea loans.txt, vacío y listo para escribir.
- `write()` le entrega texto a Python, que lo guarda en el archivo al cerrarlo. `\n` es el carácter de salto de línea: termina cada línea.
- Cuando el bloque with termina, Python cierra el archivo y todo queda guardado en el disco.

**"w" empieza de cero**

- Más tarde se presta un título nuevo, así que ejecutamos este programa para guardarlo.
- "w" vacía el archivo en cuanto lo abre. Dune y Beloved ya desaparecieron.
- Solo queda Neuromancer. Ningún error, solo datos perdidos.

**"a" agrega al final**

- Empecemos otra vez con Dune y Beloved, y abramos el archivo con "a" (de *append*, agregar).
- "a" conserva lo que hay y agrega al final.

**Vuelve a leerlo**

- Sin modo, `open()` lee. Un bucle for recorre el archivo línea por línea.
- Cada línea llega como una cadena que todavía termina en `\n`. `.strip()` lo quita antes de imprimir. Incluso los números de un archivo vuelven como cadenas.

**Idea clave:** usa with `open()` para leer y escribir archivos. "w" borra primero el archivo, "a" agrega al final y sin modo se lee. Todo lo que lees de un archivo de texto es una cadena.
:::

## Objetivos de aprendizaje

- Abrir, leer, escribir y cerrar archivos
- Usar administradores de contexto (la sentencia `with`)
- Manejar distintos modos de archivo
- Trabajar con archivos CSV
- Procesar archivos de texto línea por línea
- Manejar con elegancia los errores de archivos
- Cargar, limpiar y analizar un conjunto de datos con pandas y NumPy
- Redactar un análisis: qué hiciste, qué encontraste y de qué no estás seguro

## Temas

1. **Lo básico de los archivos**
   - Abrir y cerrar archivos
   - Modos de archivo (r, w, a, r+, etc.)
   - La sentencia `with`

2. **Leer archivos**
   - `read()`: lee el archivo completo
   - `readline()`: lee una línea
   - `readlines()`: lee todas las líneas como lista
   - Recorrer archivos con bucles

3. **Escribir archivos**
   - Escribir texto
   - Agregar al final de un archivo
   - Escribir listas

4. **Archivos CSV**
   - Leer CSV con el módulo csv
   - Escribir archivos CSV
   - Trabajar con encabezados

5. **Aplicaciones prácticas**
   - Archivos de registro (logs)
   - Procesamiento de datos
   - Archivos de configuración
   - Informes

6. **Pandas y NumPy** ([Análisis de datos con Pandas y NumPy](pandas-numpy.ipynb))
   - Cargar un CSV en un DataFrame
   - Encontrar valores que faltan, duplicados y etiquetas inconsistentes
   - Limpiar y anotar cada decisión
   - Estadística con NumPy, `groupby` y filtros

## Tareas de esta semana

```{note}
Todas las tareas se entregan en Canvas antes de las 11:59 p. m. de la fecha indicada
```

- **Tarea 2**: sigue trabajando. El capítulo de esta semana, [Análisis de datos con Pandas y NumPy](pandas-numpy.ipynb), enseña todo lo que pide: cargar, limpiar, analizar y redactar un informe sobre un conjunto de datos.
- **Discusión semanal**: participa en el foro

## Lecturas

**Obligatorias:**
- Mastrodomenico: capítulo 14
   - Parker: capítulo 5
   - Repasa los materiales del curso sobre módulos

**Recomendada (en inglés):**
- [Geeks for Geeks - File Handling](https://www.geeksforgeeks.org/python/file-handling-python/)


---

¡Empecemos con las [Operaciones con archivos](files-basics.md)!

## 🤖 Primero los fundamentos: la IA y esta semana

El código de archivos que escribe la IA funciona, pero puede sobrescribir tus datos. Los modos de archivo, las rutas y las codificaciones son la forma de asegurarte de que haga lo que querías. Los capítulos de esta semana terminan con una **comprobación de IA**.

