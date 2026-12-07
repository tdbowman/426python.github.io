# Bloque 2: Estructuras de datos y cómputo con sentido

**Duración:** semanas 5-7  
**Pregunta central:** *¿Cómo manejan e interpretan la información los programas?*

---

## 🎯 Temas del bloque

Este bloque pasa de "cómo escribir código" a "cómo trabajar con datos". Aprenderás a organizar, guardar y procesar información con las potentes estructuras de datos de Python.

Los datos están en todas partes: en archivos, bases de datos, API y en lo que escriben los usuarios. El Bloque 2 te enseña a estructurar, manipular y sacar sentido de los datos, que es la base de la programación en el mundo real.

---

## 📚 Lo que vas a aprender

### Competencias centrales
- **Trabajar con datos reales**: no solo con ejemplos de juguete
- **Reconocer patrones**: ver la estructura de la información
- **Lógica basada en datos**: tomar decisiones a partir de los datos
- **Elegir las estructuras adecuadas**: ¿listas, tuplas o diccionarios?
- **Organizar programas complejos**: varios archivos y módulos

### Habilidades técnicas
✅ Bucles (for y while)  
✅ Listas y métodos de listas  
✅ Tuplas e inmutabilidad  
✅ Diccionarios y pares clave-valor  
✅ Estructuras de datos anidadas  
✅ Importar y crear módulos  
✅ Lectura y escritura de archivos  

---

## 📅 Temas por semana

### [Semana 5: Bucles](../week05/overview.md)
- Bucles for con `range()` y `enumerate()`
- Bucles while para repetir según una condición
- Control de bucles (`break`, `continue`, `else`)
- Bucles anidados
- Patrones comunes (acumulador, búsqueda, filtro)

**Concepto clave:** los bucles automatizan la repetición, y en eso las computadoras son excelentes

### [Semana 6: Listas y tuplas](../week06/overview.md)
- Crear y manipular listas
- Métodos de listas (`append`, `insert`, `remove`, `pop`, `sort`)
- Listas por comprensión
- Las tuplas y cuándo usarlas
- Elegir entre listas y tuplas

**Concepto clave:** las listas son mutables (se pueden cambiar) y las tuplas son inmutables (fijas)

### [Semana 7: diccionarios](../week07/overview.md)
- Pares clave-valor y operaciones con diccionarios
- Métodos de los diccionarios (`.get()`, `.keys()`, `.values()`, `.items()`)
- Diccionarios anidados
- Comprensiones de diccionarios
- Combinar diccionarios con listas
- **EXAMEN PARCIAL** (abarca las semanas 1-6)

**Concepto clave:** los diccionarios conectan información relacionada mediante claves con significado

---

## 📝 Tareas de este bloque

### Ejercicios interactivos
- **Ejercicio 4**: bucles (se asigna en la semana 5 y se entrega el lunes de la semana 6)
- **Ejercicio 5**: diccionarios (se asigna en la semana 7 y se entrega en la semana 8)

### Tareas de programación
- **Tarea 1**: procesamiento de datos con funciones (se entrega el viernes de la semana 6)

### Evaluaciones
- **EXAMEN PARCIAL** (semana 7)
  - 90 minutos, en línea y supervisado en Canvas
  - Abarca las semanas 1-6
  - Fundamentos de programación, funciones, bucles, listas y tuplas

---

## 🎯 Habilidades que vas a consolidar

Al terminar el Bloque 2, podrás:

### Trabajar con datos reales
- Leer datos de distintas fuentes
- Limpiar y validar datos
- Transformar datos de un formato a otro
- Extraer conclusiones de información estructurada

### Reconocer patrones
- Identificar estructuras que se repiten
- Diseñar bucles para distintas situaciones
- Elegir las estructuras de datos adecuadas
- Optimizar la organización de los datos

### Lógica basada en datos
- Tomar decisiones a partir de los datos
- Filtrar y buscar en colecciones
- Agregar y resumir información
- Conectar datos relacionados de forma significativa

---

## 🌟 Por qué importa este bloque

**El Bloque 2 hace útiles tus programas.** Las aplicaciones reales procesan datos:

### Ejemplos del mundo real
- Las **aplicaciones web** guardan los datos de los usuarios en diccionarios
- La **ciencia de datos** analiza listas de mediciones
- Las **API** devuelven JSON (que se corresponde con los diccionarios de Python)
- Las **bases de datos** organizan los datos en formatos estructurados

### Sobre la base del Bloque 1
Ya tienes la base (Bloque 1). El Bloque 2 te da las herramientas para:
- Guardar colecciones de información (listas, tuplas, diccionarios)
- Procesar datos a gran escala (bucles)
- Organizar programas complejos (módulos)

### Preparación para el Bloque 3
El Bloque 3 se conecta con sistemas externos. Vas a necesitar:
- Analizar datos JSON (¡usa diccionarios!)
- Consultar bases de datos (¡devuelven listas de registros!)
- Procesar las respuestas de las API (¡recorres los resultados con bucles!)

---

## 💡 Consejos para tener éxito

### Estrategia semana a semana

**Semana 5:** domina los bucles antes de seguir; todo los usa  
**Semana 6:** practica los métodos de las listas hasta que te salgan solos  
**Semana 7:** haz el examen parcial (semanas 1-6) y luego empieza con los diccionarios  

### Hábitos de estudio
1. **Trabaja con datos reales**: descarga archivos CSV, procesa archivos de texto
2. **Dibuja diagramas**: visualiza las estructuras de datos en papel
3. **Practica la elección de estructuras**: ¿cuándo usar lista, diccionario o tupla?
4. **Construye miniproyectos**: calculadora de calificaciones, lista de contactos, lista de tareas
5. **Prepárate para el parcial**: repasa todos los ejercicios de las semanas 1-6

### Patrones comunes que debes dominar

**Patrón acumulador** (contar/sumar):
```python
total = 0
for item in items:
    total += item
```

**Patrón de búsqueda** (encontrar elementos):
```python
for item in items:
    if item meets criteria:
        return item
```

**Patrón de filtro** (seleccionar elementos):
```python
results = [item for item in items if condition]
```

**Patrón de diccionario** (agrupar):
```python
groups = {}
for item in items:
    key = item["category"]
    if key not in groups:
        groups[key] = []
    groups[key].append(item)
```

---

## 🎓 Guía de preparación para el parcial

### Temas que abarca (semanas 1-6)

**Semanas 1-3:** fundamentos
- Variables, tipos de datos, operadores
- Métodos de cadenas, entrada y formato

**Semana 4:** lógica y funciones
- Condicionales (if/elif/else)
- Definir y llamar funciones
- Parámetros, valores de retorno y docstrings

**Semanas 5-6:** bucles y estructuras de datos
- Bucles (for y while)
- Listas y tuplas
- Métodos y operaciones de las listas

### Cómo prepararte
1. **Repasa todos los ejercicios**: asegúrate de poder resolverlos
2. **Practica escribir funciones**: es una tarea común del examen
3. **Domina los bucles**: debes poder escribirlos desde cero
4. **Comprende las estructuras de datos**: sabe cuándo usar cada tipo
5. **Resuelve problemas anteriores**: identifica los patrones de las preguntas

### Recursos de estudio
- Ejercicios del libro (¡con calificación automática!)
- Los ejercicios 1-4 y la tarea 1
- Ejemplos de las discusiones semanales
- Horas de consulta del profesor

---

## 🚀 Para empezar

**Continúa desde el Bloque 1:** [Semana 5: Bucles](../week05/overview.md)

**O repasa:** [Bloque 1: Fundamentos](../block01/overview.md)

---

## 📊 Estructura del bloque

```
Block 2: Data Structures & Meaningful Computation
├── Week 5: Loops
├── Week 6: Lists & Tuples
└── Week 7: Dictionaries + MIDTERM

Previous: Block 1 ← Foundations
Next: Block 3 → Systems & Integration
```

---

**Recuerda:** las estructuras de datos no son solo sintaxis: son formas de pensar la información. Elegir la estructura correcta lo facilita todo.

**¿Lista o listo para trabajar con datos?** ¡Vamos! 📊
