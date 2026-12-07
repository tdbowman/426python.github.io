# Fundamentos de la sintaxis de Python

## ¿Qué es la sintaxis?

La **sintaxis** es el conjunto de reglas que definen cómo se escribe y se interpreta un programa de Python. Igual que la gramática en los idiomas humanos, la sintaxis de programación determina qué código es "correcto".

Piénsalo así:
- **Español**: "Estoy aprendiendo Python" (gramática correcta)
- **Español**: "Python aprendiendo estoy" (gramática incorrecta, aunque quizá se entienda)
- **Python**: ¡el código debe seguir las reglas de sintaxis al pie de la letra o no se ejecuta en absoluto!

## La indentación: la regla especial de Python

```{important}
Python usa la **indentación** (espacios o tabulaciones al principio de las líneas) para definir los bloques de código. Esto es propio de Python: la mayoría de los demás lenguajes usan llaves `{}` o palabras clave.
```

### Por qué importa la indentación

En Python, la indentación **no** es solo para que se lea mejor: es **obligatoria** para que el código se ejecute. La indentación le dice a Python qué líneas de código van juntas.

### Indentación correcta

```python
if 5 > 2:
    print("Five is greater than two!")
```

**Salida:**
```
Five is greater than two!
```

En este ejemplo:
- La sentencia `if` termina con dos puntos `:`
- La sentencia `print()` está **indentada** (desplazada a la derecha con una tabulación o espacios)
- Esa indentación le dice a Python: "Ejecuta este print SOLO si la condición es True"

### Indentación incorrecta: ¡error!

```python
if 5 > 2:
print("Five is greater than two!")
```

**Error:**
```
IndentationError: expected an indented block
```

Sin indentación, Python no sabe que la sentencia `print()` debe ejecutarse como parte del bloque `if`. ¡El propio mensaje de error nos dice qué está mal!

### ¿Cuánta indentación?

El estándar de la comunidad de Python (PEP 8) recomienda **4 espacios** por cada nivel de indentación. Sin embargo:
- Puedes usar tabulaciones O espacios
- Debes ser **constante**: ¡no mezcles tabulaciones y espacios!
- La mayoría de los editores (incluido Jupyter) usan 4 espacios automáticamente cuando presionas Tab

### Ejemplo: varios niveles de indentación

```python
age = 20

if age >= 18:
    print("You are an adult")
    
    if age >= 65:
        print("You qualify for senior discounts")
    else:
        print("You do not qualify for senior discounts yet")
else:
    print("You are a minor")
```

Fíjate en que hay **dos niveles** de indentación:
1. El código dentro del primer `if` está indentado una vez
2. El código dentro del `if`/`else` anidado está indentado dos veces

## Bloques de código

Un **bloque de código** es un grupo de sentencias que se trata como una sola unidad. En Python, los bloques de código se definen con:

1. **Dos puntos `:` al final de la línea anterior**
2. **La indentación de todas las líneas del bloque**

### Bloques de código comunes

Usarás bloques de código indentados para:
- Sentencias `if`/`elif`/`else` (pronto aprenderemos más sobre ellas)
- Bucles `for` (llegan en la semana 5)
- Bucles `while` (llegan en la semana 5)
- Funciones (llegan en la semana 4)
- Clases (tema avanzado)

## Saltos de línea y continuación

### Una sentencia por línea

Normalmente, cada sentencia de Python va en su propia línea:

```python
name = "Alice"
age = 25
city = "Chicago"
```

### Líneas largas

Si una línea es demasiado larga, puedes dividirla con una barra invertida `\`:

```python
total = 1 + 2 + 3 + 4 + 5 + \
        6 + 7 + 8 + 9 + 10
```

O, si estás dentro de paréntesis, corchetes o llaves, Python permite los saltos de línea automáticamente:

```python
total = (1 + 2 + 3 + 4 + 5 +
         6 + 7 + 8 + 9 + 10)
```

### Pauta de PEP 8

```{tip}
**Longitud máxima de línea:** PEP 8 recomienda que las líneas tengan menos de 79 caracteres. Así el código se lee mejor, sobre todo cuando ves varios archivos uno al lado del otro.
```

## Comentarios: documentar tu código

Los comentarios son notas en tu código que Python ignora. Son para las personas que lo leen (¡incluido tu yo del futuro!).

### Comentarios de una línea

Usa el símbolo `#`:

```python
# Esto es un comentario
print("Hello")  # Esto también es un comentario
```

Python ignora todo lo que va después de `#` en esa línea.

### Comentarios de varias líneas

Python no tiene comentarios de varias líneas oficiales, pero hay dos opciones:

**Opción 1: varios comentarios de una línea**
```python
# Este es un comentario más largo
# que ocupa varias líneas
# para explicaciones detalladas
```

**Opción 2: una cadena de varias líneas (no es oficialmente un comentario)**
```python
"""
This is technically a string, not a comment.
But if it's not assigned to a variable,
Python ignores it, so it acts like a comment.
"""
```

### Cuándo usar comentarios

```python
# Los buenos comentarios explican el PORQUÉ, no el QUÉ
user_count = user_count + 1  # Malo: el comentario solo repite el código
user_count = user_count + 1  # Bueno: se incrementa por cada nuevo registro
```

**Buenas prácticas:**
- Explica la lógica complicada
- Documenta los supuestos
- Anota por qué tomaste ciertas decisiones
- Describe el propósito de cada sección del código
- **No** te limites a repetir lo que el código hace a simple vista

## Errores de sintaxis comunes

### 1. Faltan los dos puntos

```python
# ERROR:
if x > 5
    print("Greater than 5")

# CORRECTO:
if x > 5:
    print("Greater than 5")
```

### 2. Indentación inconsistente

```python
# ERROR:
if x > 5:
    print("Line 1")
      print("Line 2")  # ¡Espacios de más!
  
# CORRECTO:
if x > 5:
    print("Line 1")
    print("Line 2")
```

### 3. Faltan comillas

```python
# ERROR:
message = Hello World

# CORRECTO:
message = "Hello World"
```

### 4. Paréntesis sin cerrar

```python
# ERROR:
print("Hello"

# CORRECTO:
print("Hello")
```

## Leer los mensajes de error

Cuando cometes un error de sintaxis, Python te da información útil:

```
  File "<ipython-input-7>", line 2
    print("Five is greater than two!")
        ^
IndentationError: expected an indented block
```

Esto te dice:
- **Dónde**: en la línea 2
- **Qué**: el problema está en la indentación
- **Por qué**: Python esperaba un bloque indentado y no lo encontró

```{tip}
**¡Los mensajes de error son tus amigos!** Léelos con atención: normalmente te dicen exactamente qué está mal y dónde buscar.
```

## Práctica: encuentra los errores de sintaxis

¿Puedes encontrar los errores en este código?

```python
name = "Alice
age = 25
if age >= 18
    print("Adult")
    print "Can vote"
```

<details>
<summary>Haz clic para ver las respuestas</summary>

**Errores:**
1. Línea 1: falta la comilla de cierre después de "Alice"
2. Línea 3: faltan los dos puntos `:` después de la condición del if
3. Línea 5: faltan los paréntesis alrededor de `"Can vote"` en la función print

**Código corregido:**
```python
name = "Alice"
age = 25
if age >= 18:
    print("Adult")
    print("Can vote")
```
</details>

```{admonition} Comprobación de IA
:class: tip
**Qué hacen aquí las herramientas de IA.** La IA casi siempre escribe código con la sintaxis correcta, y puede explicar cualquier mensaje de error que le pegues.

**Lo que necesitas saber para revisarlas.** Cómo leer tú mismo un mensaje de error: el número de línea, el tipo de error y lo que significan para Python la indentación, los dos puntos y las comillas.

**Pruébalo.** Elige uno de los ejemplos de error de esta página. Lee el mensaje de error y corrígelo tú primero; luego pídele a una IA que lo explique. ¿Encontró la misma causa? (No es para trabajos calificados; consulta la política de uso de IA del curso.)
```

## Resumen

Reglas de sintaxis clave que debes recordar:

✅ **La indentación define los bloques de código**: usa 4 espacios de forma constante  
✅ **Los dos puntos `:` abren bloques de código**: if, for, while, funciones  
✅ **Los comentarios usan `#`**: explica tu código para los demás (y para ti)  
✅ **Una sentencia por línea**: salvo que uses continuación  
✅ **Los mensajes de error ayudan**: ¡léelos con atención!  

## ¡Pruébalo tú!

```{admonition} Ejercicio de práctica
:class: tip

Abre una celda nueva en un cuaderno de Jupyter y:

1. Escribe una sentencia if que compruebe si un número es positivo
2. Usa la indentación correcta
3. Agrega un comentario que explique qué hace el código
4. Quita la indentación y mira qué error obtienes
5. Quita los dos puntos y mira qué error obtienes

¡Experimenta rompiendo el código: así entiendes qué hace cada regla de sintaxis!
```

---

**Siguiente:** ¡aprende sobre los [Tipos de datos](data-types.md) en Python!
