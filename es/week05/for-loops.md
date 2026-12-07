# Bucles en Python

## ¿Qué son los bucles?

Los bucles te permiten repetir código muchas veces sin escribirlo una y otra vez. Son esenciales para procesar colecciones de datos y automatizar tareas repetitivas.

## Bucles for

Los bucles for recorren una secuencia (lista, cadena, rango, etc.).

### Bucle for básico

```python
# Recorre una lista
fruits = ["apple", "banana", "cherry"]

for fruit in fruits:
    print(fruit)

# Salida:
# apple
# banana
# cherry
```

### La función range()

`range()` genera una secuencia de números:

```python
# range(stop): de 0 a stop-1
for i in range(5):
    print(i)  # Imprime: 0, 1, 2, 3, 4

# range(start, stop)
for i in range(2, 6):
    print(i)  # Imprime: 2, 3, 4, 5

# range(start, stop, step)
for i in range(0, 10, 2):
    print(i)  # Imprime: 0, 2, 4, 6, 8
```

### Recorrer cadenas

```python
name = "Python"

for letter in name:
    print(letter)
# Imprime cada letra en una línea nueva
```

### Usar enumerate()

Obtén el índice y el valor a la vez:

```python
fruits = ["apple", "banana", "cherry"]

for index, fruit in enumerate(fruits):
    print(f"{index}: {fruit}")

# Salida:
# 0: apple
# 1: banana
# 2: cherry
```

### Ejemplos prácticos de bucles for

**Ejemplo 1: suma números**
```python
numbers = [1, 2, 3, 4, 5]
total = 0

for num in numbers:
    total += num

print(f"Sum: {total}")  # Sum: 15
```

**Ejemplo 2: calcula un promedio**
```python
grades = [85, 92, 78, 90, 88]
total = 0

for grade in grades:
    total += grade

average = total / len(grades)
print(f"Average: {average:.1f}")  # Average: 86.6
```

**Ejemplo 3: procesa nombres**
```python
names = ["alice", "bob", "charlie"]

for name in names:
    print(name.title())  # Pon en mayúscula la inicial de cada nombre
```

## Bucles while

Los bucles while se repiten mientras una condición sea True.

### Bucle while básico

```python
count = 0

while count < 5:
    print(count)
    count += 1  # FUNDAMENTAL: ¡la condición tiene que cambiar en algún momento!

# Imprime: 0, 1, 2, 3, 4
```

### Bucle para pedir datos

```python
password = ""

while password != "secret":
    password = input("Enter password: ")

print("Access granted!")
```

### Validar la entrada

```python
while True:
    age_str = input("Enter your age: ")
    
    if age_str.isdigit():
        age = int(age_str)
        if 0 < age < 120:
            break  # Sale del bucle: ¡entrada válida!
        else:
            print("Age must be between 1 and 119")
    else:
        print("Please enter a number")

print(f"Your age is {age}")
```

### Evitar los bucles infinitos

```{warning}
**¡Los bucles infinitos no terminan nunca!** Asegúrate siempre de que la condición pueda volverse False.

```python
# MAL: bucle infinito:
count = 0
while count < 10:
    print(count)
    # ¡Se nos olvidó incrementar count!

# BIEN: terminará:
count = 0
while count < 10:
    print(count)
    count += 1  # La condición acabará siendo False

```
```
## Sentencias de control de bucles

### break: sale del bucle antes de tiempo

```python
# Encuentra el primer número par
numbers = [1, 3, 5, 8, 9, 10]

for num in numbers:
    if num % 2 == 0:
        print(f"Found even number: {num}")
        break  # Deja de buscar, ya encontramos uno

# Salida: Found even number: 8
```

### continue: pasa a la siguiente vuelta

```python
# Imprime solo los números impares
for i in range(10):
    if i % 2 == 0:
        continue  # Sáltate los números pares
    print(i)

# Imprime: 1, 3, 5, 7, 9
```

### else en los bucles

El bloque `else` se ejecuta si el bucle termina normalmente (sin `break`):

```python
# Busca un elemento
items = ["apple", "banana", "cherry"]
search = "grape"

for item in items:
    if item == search:
        print(f"Found {search}!")
        break
else:
    print(f"{search} not found")

# Salida: grape not found
```

## Bucles anidados

Bucles dentro de bucles; útiles para datos multidimensionales:

```python
# Tabla de multiplicar
for i in range(1, 4):
    for j in range(1, 4):
        product = i * j
        print(f"{i} x {j} = {product}")
    print()  # Línea en blanco después de cada fila

# Salida:
# 1 x 1 = 1
# 1 x 2 = 2
# 1 x 3 = 3
#
# 2 x 1 = 2
# 2 x 2 = 4
# 2 x 3 = 6
# ...
```

**Ejemplo de patrón:**
```python
for i in range(5):
    for j in range(i + 1):
        print("*", end="")
    print()  # Línea nueva

# Salida:
# *
# **
# ***
# ****
# *****
```

## Ejemplos prácticos

### Ejemplo 1: calculadora de calificaciones

```python
# Pide varias calificaciones al usuario
grades = []

while True:
    grade_input = input("Enter grade (or 'done' to finish): ")
    
    if grade_input.lower() == 'done':
        break
    
    if grade_input.isdigit():
        grade = int(grade_input)
        if 0 <= grade <= 100:
            grades.append(grade)
        else:
            print("Grade must be 0-100")
    else:
        print("Please enter a number")

# Calcula las estadísticas
if grades:
    average = sum(grades) / len(grades)
    highest = max(grades)
    lowest = min(grades)
    
    print(f"\nStatistics for {len(grades)} grades:")
    print(f"Average: {average:.1f}")
    print(f"Highest: {highest}")
    print(f"Lowest: {lowest}")
```

### Ejemplo 2: encuentra números primos

```python
# Encuentra todos los números primos hasta n
n = 20
primes = []

for num in range(2, n + 1):
    is_prime = True
    
    for divisor in range(2, int(num ** 0.5) + 1):
        if num % divisor == 0:
            is_prime = False
            break
    
    if is_prime:
        primes.append(num)

print(f"Primes up to {n}: {primes}")
```

### Ejemplo 3: procesa una lista de compras

```python
shopping_list = []

print("Shopping List Builder")
print("Enter items (type 'done' when finished)")

while True:
    item = input("Item: ").strip()
    
    if item.lower() == 'done':
        break
    
    if item:
        shopping_list.append(item.title())
    else:
        print("Please enter an item name")

# Muestra la lista
print("\nYour Shopping List:")
for index, item in enumerate(shopping_list, start=1):
    print(f"{index}. {item}")
```

## Patrones comunes

### Patrón acumulador

```python
# Cuenta los números positivos
numbers = [5, -2, 8, -1, 3, 0]
positive_count = 0

for num in numbers:
    if num > 0:
        positive_count += 1

print(f"Positive numbers: {positive_count}")
```

### Patrón de búsqueda

```python
# Encuentra la posición de un elemento
names = ["Alice", "Bob", "Charlie", "David"]
search_name = "Charlie"
position = -1

for index, name in enumerate(names):
    if name == search_name:
        position = index
        break

if position != -1:
    print(f"Found at position {position}")
else:
    print("Not found")
```

### Patrón de filtro

```python
# Obtén los números pares
numbers = [1, 2, 3, 4, 5, 6, 7, 8]
even_numbers = []

for num in numbers:
    if num % 2 == 0:
        even_numbers.append(num)

print(even_numbers)  # [2, 4, 6, 8]
```

## Consejos de eficiencia con bucles

```{tip}
1. **Calcula de antemano cuando puedas**: no vuelvas a calcular el mismo valor en cada vuelta
2. **Sal pronto**: sal del bucle en cuanto encuentres lo que necesitas
3. **Usa el bucle adecuado**: for cuando conoces el número de vueltas, while para condiciones
4. **No modifiques una lista mientras la recorres**: puede producir un comportamiento inesperado
```

## Ejercicios de práctica

```{admonition} Pruébalo tú
:class: tip

1. **FizzBuzz:** imprime los números del 1 al 100, pero:
   - "Fizz" para los múltiplos de 3
   - "Buzz" para los múltiplos de 5
   - "FizzBuzz" para los múltiplos de ambos

2. **Invierte una cadena:** usa un bucle para invertir cualquier cadena

3. **Seguridad de una contraseña:** comprueba que la contraseña tenga:
   - Al menos 8 caracteres
   - Mayúsculas y minúsculas
   - Al menos un dígito

4. **Juego de adivinar el número:** la computadora elige un número al azar y el usuario adivina hasta acertar
```

```{admonition} Comprobación de IA
:class: tip
**Qué hacen aquí las herramientas de IA.** La IA escribe bucles `for` y `while` en segundos, incluidos los errores clásicos: rangos con uno de más o de menos, bucles que nunca terminan y listas que cambian mientras se recorren.

**Lo que necesitas saber para revisarlas.** Qué incluye y qué excluye `range()`, qué hace que un bucle `while` termine y por qué no debes quitar elementos de una lista que estás recorriendo.

**Pruébalo.** Pídele a una IA un bucle que quite los libros vencidos de una lista mientras la recorre. Pruébalo con dos libros vencidos seguidos. ¿Se quitan los dos? (No es para trabajos calificados; consulta la política de uso de IA del curso.)
```

## Resumen

✅ **Bucles for**: recorren secuencias  
✅ **Bucles while**: repiten mientras la condición sea True  
✅ **break**: sale del bucle antes de tiempo  
✅ **continue**: pasa a la siguiente vuelta  
✅ **Bucles anidados**: bucles dentro de bucles  
✅ **Patrones comunes**: acumular, buscar, filtrar  

---

**Siguiente:** ¡practica con los ejercicios!
