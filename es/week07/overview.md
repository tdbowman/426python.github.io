# Semana 7: Diccionarios

## Descripción general

¡Te damos la bienvenida a la semana 7! Los diccionarios son una de las estructuras de datos más potentes de Python. Te permiten guardar datos como pares clave-valor, lo que facilita organizar y recuperar información de forma eficiente.

```{important}
**¡EXAMEN PARCIAL ESTA SEMANA!**
Prepárate para demostrar que comprendes los conceptos de las semanas 1-6.
```

## Mira: diccionarios

:::{iframe} https://tdbowman.github.io/426python.github.io/videos/es-week07.html
:width: 100%
:label: week07-animation

**Animación de la semana 7 (1:04).** Buscar las cosas por su nombre en lugar de por su posición. Observa el código a la izquierda y, a la derecha, lo que Python guarda e imprime. Puedes pausar cuando quieras.
:::

:::{dropdown} Versión en texto de la animación
**Cuenta los préstamos**

- Un diccionario guarda pares clave: valor. Vamos a contar los préstamos de cada título usando el título como clave. `{}` es un diccionario vacío.
- `counts.get(title, 0)` significa: la cuenta de este título, o 0 si el título todavía no es una clave. Súmale 1 y guárdalo de nuevo.
- Tres préstamos y un diccionario vacío para contarlos.
- 'Dune' todavía no es una clave, así que `.get()` da 0. 0 + 1 = 1, guardado en 'Dune'.
- 'Beloved' también es nuevo, así que recibe su propia clave con una cuenta de 1.
- 'Dune' otra vez. Ahora sí es una clave, así que `.get()` devuelve 1, y 1 + 1 = 2.
- Cada título aparece una sola vez, con su total.

**Claves que faltan**

- ¿Y un título que nadie pidió prestado? Los corchetes exigen que la clave exista.
- KeyError: no existe la clave 'Neuromancer', así que Python se detiene.
- Cuando una clave puede faltar, usa `.get()` con un valor predeterminado. Neuromancer tiene 0 préstamos, y nada se rompe.

**Idea clave:** los diccionarios buscan por clave, no por posición. `counts.get(key, 0)` lee sin peligro una clave que quizá todavía no existe. `counts[key]` lanza un KeyError cuando no existe.
:::

## Objetivos de aprendizaje

Al terminar esta semana, podrás:

- Crear y usar diccionarios con pares clave-valor
- Acceder a los elementos de un diccionario, agregarlos, modificarlos y eliminarlos
- Usar los métodos de diccionarios con eficacia
- Recorrer diccionarios con bucles
- Anidar diccionarios y combinarlos con listas
- Elegir las estructuras de datos adecuadas para cada problema
- Aplicar los diccionarios a situaciones del mundo real

## Temas

1. **Lo básico de los diccionarios**
   - Crear diccionarios
   - El concepto de par clave-valor
   - Acceder a los valores por su clave
   - Mutabilidad de los diccionarios

2. **Métodos de diccionarios**
   - `.get()`, `.keys()`, `.values()`, `.items()`
   - `.update()`, `.pop()`, `.clear()`
   - `.setdefault()`, `dict.fromkeys()`

3. **Trabajar con diccionarios**
   - Agregar y modificar elementos
   - Eliminar elementos
   - Comprobar si algo pertenece con `in`
   - Recorrer claves, valores y elementos

4. **Técnicas avanzadas**
   - Diccionarios anidados
   - Diccionarios por comprensión
   - Combinar diccionarios con listas
   - Valores predeterminados y manejo de errores

5. **Aplicaciones prácticas**
   - Gestión de contactos
   - Tablas de consulta de datos
   - Ajustes de configuración
   - Contar y clasificar

## Tareas de esta semana

```{note}
Todas las tareas se entregan en Canvas antes de las 11:59 p. m. de la fecha indicada
```

- **Ejercicio 5**: a fondo con los diccionarios (se asigna esta semana)
- **Tarea 1**: se entrega esta semana (Procesamiento de datos con listas y tuplas)
- **Idea del proyecto en grupo**: se entrega esta semana
- **EXAMEN PARCIAL**: abarca las semanas 1-6
- **Discusión semanal**: participa en el foro

## Lecturas

**Obligatorias:**
- Mastrodomenico, R. (2022): capítulo 9
   - Parker, J. R. (2021): capítulo 8
   - Speight, A. (2020): capítulo 8

**Recomendadas (en inglés):**
- [W3Schools - Python Dictionaries - W3Schools](https://www.w3schools.com/python/python_dictionaries.asp)
- [Real Python - Dictionaries](https://realpython.com/python-dicts/)

## Conceptos clave

```{important}
**Los diccionarios usan claves en lugar de índices.** A diferencia de las listas, donde accedes a los elementos por su posición (0, 1, 2...), los diccionarios te permiten acceder a ellos con claves que tienen significado ("name", "age", "email").
```

### Por qué importan los diccionarios

Los diccionarios están por todas partes en la programación real:
- Los **datos JSON** de las API web usan la estructura de un diccionario
- Los **registros de una base de datos** se corresponden de forma natural con diccionarios
- Los **archivos de configuración** guardan ajustes como pares clave-valor
- **Búsquedas rápidas**: encontrar datos por su clave es muy eficiente
- **Código legible**: `person["name"]` es más claro que `person[0]`

## Diccionarios, listas y tuplas

**Listas:** ordenadas, con índices por posición, mutables  
**Tuplas:** ordenadas, con índices por posición, inmutables  
**Diccionarios:** no ordenados*, con índices por clave, mutables  

*Nota: desde Python 3.7, los diccionarios conservan el orden de inserción

## ¿Qué cambia esta semana?

Las **semanas 1-6** se centraron en datos secuenciales (listas, tuplas).  
La **semana 7** presenta los **datos asociativos**: conectar información relacionada.

En lugar de:
```python
student = ["Alice", 20, "Computer Science", 3.8]  # ¿Qué significa cada uno?
```

Usa:
```python
student = {
    "name": "Alice",
    "age": 20,
    "major": "Computer Science",
    "gpa": 3.8
}  # ¡Se explica solo!
```

## Consejos para tener éxito

1. **Piensa en clave-valor**: cada dato necesita una clave descriptiva
2. **Las claves deben ser únicas**: una clave repetida sobrescribe el valor anterior
3. **Las claves deben ser inmutables**: usa cadenas, números o tuplas como claves
4. **Usa .get()**: es más seguro que los corchetes cuando la clave puede faltar
5. **Practica con datos reales**: crea diccionarios para contactos, inventario, etc.

## Errores comunes que debes evitar

```{warning}
**Cuidado con:**
- Usar listas como claves de diccionario (son mutables: ¡no funciona!)
- Olvidar las comillas en las claves de tipo cadena
- Intentar acceder a claves que faltan sin .get()
- Modificar un diccionario mientras lo recorres
- Confundir los diccionarios `{}` con los conjuntos `{1, 2, 3}`
```

## Preparación para el examen parcial

El parcial abarca las semanas 1-6:
- Variables y tipos de datos
- Operadores y expresiones
- Manipulación de cadenas
- Condicionales (if/elif/else)
- Funciones
- Bucles (for y while)
- Listas y tuplas

**Consejos de estudio:**
- Repasa todos los ejercicios de las semanas 1-6
- Practica escribir funciones
- Resuelve problemas con bucles
- Comprende los métodos de listas
- Sé capaz de depurar código

---

¡Empecemos con [Lo básico de los diccionarios](dictionaries-basics.md)!

## 🤖 Primero los fundamentos: la IA y esta semana

La IA combina y actualiza diccionarios en una sola línea. Saber que las claves son únicas es la forma de notar cuando los datos se sobrescriben sin avisar. Los capítulos de esta semana terminan con una **comprobación de IA**.

