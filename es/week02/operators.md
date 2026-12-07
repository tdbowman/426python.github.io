# Operadores y manipulación de cadenas

## Operadores matemáticos

Python admite todas las operaciones matemáticas que esperarías de una calculadora, ¡y más!

### Operadores aritméticos básicos

| Operador | Nombre | Ejemplo | Resultado |
|----------|------|---------|--------|
| `+` | Suma | `5 + 3` | `8` |
| `-` | Resta | `5 - 3` | `2` |
| `*` | Multiplicación | `5 * 3` | `15` |
| `/` | División | `5 / 2` | `2.5` |
| `//` | División entera | `5 // 2` | `2` |
| `%` | Módulo (resto) | `5 % 2` | `1` |
| `**` | Potencia | `5 ** 2` | `25` |

### Ejemplos

```python
# Suma
x = 10 + 5
print(x)  # Salida: 15

# Resta  
y = 10 - 5
print(y)  # Salida: 5

# Multiplicación
z = 10 * 5
print(z)  # Salida: 50

# División (siempre devuelve un float)
w = 10 / 5
print(w)  # Salida: 2.0
```

### División: / frente a //

```{important}
Python tiene **dos** operadores de división:
- `/`: división normal (devuelve un float)
- `//`: división entera (devuelve un entero, redondeado hacia abajo)
```

```python
# División normal
print(7 / 2)   # Salida: 3.5

# División entera (redondea hacia abajo)
print(7 // 2)  # Salida: 3

# También funciona con números negativos
print(-7 // 2)  # Salida: -4 (redondea hacia abajo, al número más negativo)
```

### El operador módulo %

El operador módulo `%` te da el **resto** de una división:

```python
print(7 % 2)   # Salida: 1 (7 entre 2 da 3 y sobra 1)
print(10 % 3)  # Salida: 1 (10 entre 3 da 3 y sobra 1)
print(15 % 4)  # Salida: 3 (15 entre 4 da 3 y sobran 3)

# Uso común: comprobar si un número es par o impar
number = 8
if number % 2 == 0:
    print("Even")
else:
    print("Odd")
```

### Potencia **

Usa `**` para elevar un número a una potencia:

```python
# Elevar un número al cuadrado
print(5 ** 2)  # Salida: 25 (5 al cuadrado)

# Elevar un número al cubo
print(2 ** 3)  # Salida: 8 (2 al cubo)

# Raíz cuadrada (elevar a la potencia 0.5)
print(16 ** 0.5)  # Salida: 4.0
```

## Orden de las operaciones (jerarquía)

Python sigue el orden estándar de las operaciones matemáticas (en inglés se recuerda con la sigla PEMDAS):

1. **P**aréntesis
2. **E**xponentes (potencias)  
3. **M**ultiplicación y **D**ivisión (de izquierda a derecha)
4. **A**dición (suma) y **S**ustracción (resta) (de izquierda a derecha)

### Ejemplos

```python
# Sin paréntesis
x = 1 + 2 * 3
print(x)  # Salida: 7 (primero la multiplicación: 1 + 6)

# Con paréntesis
x = (1 + 2) * 3
print(x)  # Salida: 9 (primero los paréntesis: 3 * 3)

# Expresión compleja
x = ((((13 + 5) * 2) - 4) / 2) - 13
print(x)  # Salida: 3.0
```

**Paso a paso:**
```
((((13 + 5) * 2) - 4) / 2) - 13
(((18 * 2) - 4) / 2) - 13        # Primero los paréntesis más internos
((36 - 4) / 2) - 13              # Los siguientes paréntesis
(32 / 2) - 13                     # División
16 - 13                           # Resta
3
```

```{tip}
**Si tienes dudas, ¡usa paréntesis!** Hacen tu código más legible y garantizan que las operaciones ocurran en el orden que quieres.
```

## Operadores de comparación

Los operadores de comparación comparan dos valores y devuelven `True` o `False`:

| Operador | Significado | Ejemplo | Resultado |
|----------|---------|---------|--------|
| `==` | Igual a | `5 == 5` | `True` |
| `!=` | Distinto de | `5 != 3` | `True` |
| `>` | Mayor que | `5 > 3` | `True` |
| `<` | Menor que | `5 < 3` | `False` |
| `>=` | Mayor o igual que | `5 >= 5` | `True` |
| `<=` | Menor o igual que | `5 <= 3` | `False` |

### Error común: = frente a ==

```{warning}
**No los confundas:**
- `=` sirve para la **asignación** (guardar un valor)
- `==` sirve para la **comparación** (comprobar igualdad)
```

```python
# Asignación (=)
x = 5  # Guarda el valor 5 en la variable x

# Comparación (==)
if x == 5:  # Comprueba si x es igual a 5
    print("x is five")
```

## Trabajar con distintos tipos de datos

### Números (int y float)

Cuando usas operadores con números, el resultado depende de los tipos:

```python
# int + int = int
result = 5 + 3
print(type(result))  # <class 'int'>

# float + float = float
result = 5.0 + 3.0
print(type(result))  # <class 'float'>

# int + float = float (Python convierte a float)
result = 5 + 3.0
print(type(result))  # <class 'float'>

# La división siempre devuelve un float
result = 10 / 2
print(type(result))  # <class 'float'> (aunque sea 5.0)
```

### Las cadenas y el operador +

Con cadenas, `+` significa **concatenación** (unir cadenas), NO suma:

```python
# Concatenación de cadenas
first_name = "John"
last_name = "Doe"
full_name = first_name + " " + last_name
print(full_name)  # Salida: John Doe

# Varias concatenaciones
quote = "The sky above the port " + "was the color of television, " + \
        "tuned to a dead channel."
print(quote)
```

### Repetir cadenas con *

Puedes usar `*` para repetir cadenas:

```python
print("Ha" * 3)     # Salida: HaHaHa
print("=" * 20)     # Salida: ====================
print("-" * 10)     # Salida: ----------
```

## Errores de tipo comunes

### No se puede concatenar una cadena y un número

```python
# Esto causa un ERROR:
first_var = "The answer is: "
second_var = 42
print(first_var + second_var)  # ¡TypeError!
```

**Mensaje de error:**
```
TypeError: can only concatenate str (not "int") to str
```

Python no te deja sumar directamente una cadena y un número: tienes que convertir uno de los dos para que coincidan los tipos.

## Conversión de tipos

Usa estas funciones para convertir de un tipo a otro:

| Función | Propósito | Ejemplo |
|----------|---------|---------|
| `str()` | Convertir a cadena | `str(42)` → `"42"` |
| `int()` | Convertir a entero | `int("42")` → `42` |
| `float()` | Convertir a float | `float("3.14")` → `3.14` |
| `bool()` | Convertir a booleano | `bool(1)` → `True` |

### Convertir números en cadenas

```python
first_var = "The answer is: "
second_var = 42

# Convierte el número en cadena
sentence = first_var + str(second_var)
print(sentence)  # Salida: The answer is: 42
```

### Convertir cadenas en números

```python
# De cadena a entero
age_string = "25"
age_number = int(age_string)
print(age_number + 5)  # Salida: 30

# De cadena a float
price_string = "19.99"
price_number = float(price_string)
print(price_number * 2)  # Salida: 39.98
```

### Errores de conversión

Cuidado: no todas las conversiones son posibles:

```python
# Esto funciona:
int("42")  # Devuelve 42

# Esto causa un ERROR:
int("Hello")  # ValueError: invalid literal for int()

# Esto funciona:
float("3.14")  # Devuelve 3.14

# Esto causa un ERROR:
int("3.14")  # ValueError: invalid literal for int()
# Usa int(float("3.14")) en su lugar
```

## Métodos de cadenas (adelanto)

Python tiene muchos métodos integrados para trabajar con cadenas. Aquí va un adelanto (los veremos con más detalle en la semana 3):

```python
message = "Hello World"

# Convierte a mayúsculas
print(message.upper())  # HELLO WORLD

# Convierte a minúsculas
print(message.lower())  # hello world

# Reemplaza texto
print(message.replace("World", "Python"))  # Hello Python

# Divide en palabras
print(message.split())  # ['Hello', 'World']
```

## Ejemplos prácticos

### Ejemplo 1: calcular promedios

```python
# Calcula el promedio de tres calificaciones de examen
score1 = 85
score2 = 92
score3 = 78

average = (score1 + score2 + score3) / 3
print("Average score:", average)  # Salida: Average score: 85.0
```

### Ejemplo 2: conversión de temperatura

```python
# Convierte de Fahrenheit a Celsius
# Fórmula: C = (F - 32) * 5/9

fahrenheit = 98.6
celsius = (fahrenheit - 32) * 5 / 9
print(fahrenheit, "°F is", celsius, "°C")
# Salida: 98.6 °F is 37.0 °C
```

### Ejemplo 3: construir mensajes

```python
# Crea un saludo personalizado
name = "Alice"
age = 25
city = "Chicago"

message = "Hello, " + name + "! " + \
          "You are " + str(age) + " years old " + \
          "and you live in " + city + "."
          
print(message)
# Salida: Hello, Alice! You are 25 years old and you live in Chicago.
```

```{admonition} Comprobación de IA
:class: tip
**Qué hacen aquí las herramientas de IA.** La IA escribe cálculos rápidamente, elige entre `/`, `//` y `%` y convierte los tipos por ti.

**Lo que necesitas saber para revisarlas.** La división frente a la división entera, el resto, la precedencia de los operadores y qué pasa cuando sumas una cadena y un número.

**Pruébalo.** Pídele a una IA código que reparta una multa de $100 en partes iguales entre 3 usuarios. ¿Qué pasa con el centavo que sobra? (No es para trabajos calificados; consulta la política de uso de IA del curso.)
```

## Resumen

Conceptos clave:

✅ **Operadores aritméticos**: `+`, `-`, `*`, `/`, `//`, `%`, `**`  
✅ **Orden de las operaciones**: jerarquía (usa paréntesis para mayor claridad)  
✅ **Operadores de comparación**: `==`, `!=`, `>`, `<`, `>=`, `<=`  
✅ **Concatenación de cadenas**: usa `+` para unir cadenas  
✅ **Conversión de tipos**: `str()`, `int()`, `float()` para convertir tipos  
✅ **Cuidado con los errores de tipo**: no puedes mezclar cadenas y números sin convertir  

## ¡Pruébalo tú!

```{admonition} Ejercicio de práctica
:class: tip

Crea una celda en un cuaderno de Jupyter y escribe código para:

1. Calcular el área de un círculo (π × r²) con radio = 5
   - Pista: usa 3.14159 para π, o `**` para elevar al cuadrado
2. Convertir una temperatura de Celsius a Fahrenheit
   - Fórmula: F = C × 9/5 + 32
3. Crear una cadena que diga "I am [age] years old" con variables y concatenación
4. Calcular cuánto sería una propina del 15 % sobre una cuenta de restaurante de $47.50

¡Intenta hacer cada cálculo e imprime los resultados con mensajes descriptivos!
```

---

**Siguiente:** ¡practica con el [cuaderno interactivo de tipos de datos](data-types.ipynb)!
