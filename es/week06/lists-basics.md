# Listas y tuplas

## Listas: colecciones ordenadas y mutables

Las listas guardan varios elementos en una sola variable. Son una de las estructuras de datos más usadas de Python.

### Crear listas

```python
# Lista vacía
my_list = []

# Lista con elementos
fruits = ["apple", "banana", "cherry"]
numbers = [1, 2, 3, 4, 5]
mixed = [1, "hello", 3.14, True]  # Puede mezclar tipos

# Con el constructor list()
my_list = list()
```

### Acceder a los elementos de una lista

```python
fruits = ["apple", "banana", "cherry", "date"]
#          0        1          2         3
#         -4       -3         -2        -1

# Índices positivos
print(fruits[0])   # "apple"
print(fruits[2])   # "cherry"

# Índices negativos (desde el final)
print(fruits[-1])  # "date" (el último elemento)
print(fruits[-2])  # "cherry"
```

### Rebanar listas

```python
numbers = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

# [inicio:fin]: el fin no se incluye
print(numbers[2:5])    # [2, 3, 4]
print(numbers[:4])     # [0, 1, 2, 3] (desde el principio)
print(numbers[6:])     # [6, 7, 8, 9] (hasta el final)
print(numbers[-3:])    # [7, 8, 9] (los 3 últimos)

# [inicio:fin:paso]
print(numbers[::2])    # [0, 2, 4, 6, 8] (uno de cada 2)
print(numbers[::-1])   # [9, 8, 7...0] (al revés)
```

## Métodos de listas: modificar listas

### Agregar elementos

```python
fruits = ["apple", "banana"]

# append(): agrega al final
fruits.append("cherry")
print(fruits)  # ["apple", "banana", "cherry"]

# insert(): agrega en una posición concreta
fruits.insert(1, "blueberry")
print(fruits)  # ["apple", "blueberry", "banana", "cherry"]

# extend(): agrega varios elementos
fruits.extend(["date", "elderberry"])
print(fruits)  # ["apple", "blueberry", "banana", "cherry", "date", "elderberry"]
```

### Quitar elementos

```python
fruits = ["apple", "banana", "cherry", "banana"]

# remove(): quita la primera aparición
fruits.remove("banana")
print(fruits)  # ["apple", "cherry", "banana"]

# pop(): quita un elemento y lo devuelve
last_fruit = fruits.pop()  # Quita el último elemento
print(last_fruit)  # "banana"
print(fruits)  # ["apple", "cherry"]

# pop(index): quita el elemento de una posición concreta
first_fruit = fruits.pop(0)
print(first_fruit)  # "apple"

# del: elimina por índice o por rebanada
fruits = ["apple", "banana", "cherry", "date"]
del fruits[1]  # Elimina banana
print(fruits)  # ["apple", "cherry", "date"]

# clear(): quita todos los elementos
fruits.clear()
print(fruits)  # []
```

### Organizar listas

```python
numbers = [3, 1, 4, 1, 5, 9, 2]

# sort(): ordena en su lugar
numbers.sort()
print(numbers)  # [1, 1, 2, 3, 4, 5, 9]

# sort(reverse=True): de mayor a menor
numbers.sort(reverse=True)
print(numbers)  # [9, 5, 4, 3, 2, 1, 1]

# sorted(): devuelve una lista nueva ordenada (la original no cambia)
original = [3, 1, 4]
sorted_list = sorted(original)
print(original)     # [3, 1, 4] (sin cambios)
print(sorted_list)  # [1, 3, 4]

# reverse(): invierte en su lugar
numbers.reverse()
print(numbers)
```

### Buscar y contar

```python
fruits = ["apple", "banana", "cherry", "banana"]

# index(): encuentra la primera aparición
position = fruits.index("banana")
print(position)  # 1

# count(): cuenta las apariciones
count = fruits.count("banana")
print(count)  # 2

# operador in: comprueba si pertenece
if "apple" in fruits:
    print("Apple is in the list!")

# len(): obtiene la longitud
print(len(fruits))  # 4
```

## Recorrer listas con bucles

```python
fruits = ["apple", "banana", "cherry"]

# Bucle sencillo
for fruit in fruits:
    print(fruit)

# Con índice
for i in range(len(fruits)):
    print(f"{i}: {fruits[i]}")

# Con enumerate (¡mejor!)
for index, fruit in enumerate(fruits):
    print(f"{index}: {fruit}")

# Con un número inicial
for num, fruit in enumerate(fruits, start=1):
    print(f"{num}. {fruit}")
```

## Listas por comprensión

Crea listas nuevas de forma concisa:

```python
# A la manera tradicional
squares = []
for i in range(10):
    squares.append(i ** 2)

# Lista por comprensión
squares = [i ** 2 for i in range(10)]
print(squares)  # [0, 1, 4, 9, 16, 25, 36, 49, 64, 81]

# Con condición
even_squares = [i ** 2 for i in range(10) if i % 2 == 0]
print(even_squares)  # [0, 4, 16, 36, 64]

# Transforma cadenas
names = ["alice", "bob", "charlie"]
caps = [name.upper() for name in names]
print(caps)  # ["ALICE", "BOB", "CHARLIE"]
```

## Listas anidadas

```python
# Lista 2D (matriz)
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

# Accede a los elementos
print(matrix[0])     # [1, 2, 3]
print(matrix[0][0])  # 1
print(matrix[1][2])  # 6

# Recorre la lista 2D
for row in matrix:
    for item in row:
        print(item, end=" ")
    print()  # Línea nueva después de cada fila
```

## Tuplas: colecciones ordenadas e inmutables

Las tuplas son como las listas, pero **no se pueden cambiar** después de crearlas.

### Crear tuplas

```python
# Tupla con paréntesis
coordinates = (10, 20)
rgb = (255, 0, 128)

# Sin paréntesis (empaquetado de tuplas)
point = 5, 10

# Tupla de un solo elemento (¡necesita coma!)
single = (42,)  # Tupla
not_tuple = (42)  # ¡Solo un número!

# Tupla vacía
empty = ()
```

### Acceder a las tuplas

```python
point = (10, 20, 30)

# Los mismos índices que en las listas
print(point[0])   # 10
print(point[-1])  # 30

# El rebanado también funciona
print(point[1:])  # (20, 30)
```

### Desempaquetado de tuplas

```python
# Asigna los valores de la tupla a variables
coordinates = (10, 20)
x, y = coordinates
print(x)  # 10
print(y)  # 20

# Intercambia variables
a = 5
b = 10
a, b = b, a  # ¡Intercambio!
print(a, b)  # 10, 5

# Varios valores de retorno desde una función
def get_stats():
    return 100, 85, 92  # Devuelve una tupla

high, low, avg = get_stats()
```

### Métodos de tuplas

```python
numbers = (1, 2, 3, 2, 4, 2)

# count(): cuenta las apariciones
print(numbers.count(2))  # 3

# index(): encuentra la primera aparición
print(numbers.index(3))  # 2

# len(): obtiene la longitud
print(len(numbers))  # 6
```

### ¿Por qué usar tuplas?

```{tip}
Usa tuplas cuando:
- Los datos no deban cambiar (coordenadas, colores RGB, fechas)
- Devuelvas varios valores desde una función
- Necesites claves de diccionario (¡las listas no pueden ser claves!)
- Quieras algo un poco más rápido y que ocupe menos memoria que las listas
```

## Comparación entre listas y tuplas

```python
# Listas: mutables
my_list = [1, 2, 3]
my_list[0] = 99  # Bien: se puede modificar
my_list.append(4)  # Bien: se pueden agregar elementos

# Tuplas: inmutables
my_tuple = (1, 2, 3)
# my_tuple[0] = 99  # ERROR: no se puede modificar
# my_tuple.append(4)  # ERROR: no existe el método append
```

## Ejemplos prácticos

### Ejemplo 1: gestor de calificaciones

```python
# Guarda y analiza calificaciones
grades = []

# Pide las calificaciones al usuario
while True:
    grade = input("Enter grade (or 'done'): ")
    if grade.lower() == 'done':
        break
    if grade.isdigit():
        grades.append(int(grade))

# Calcula las estadísticas
if grades:
    average = sum(grades) / len(grades)
    highest = max(grades)
    lowest = min(grades)
    
    print(f"Average: {average:.1f}")
    print(f"Highest: {highest}")
    print(f"Lowest: {lowest}")
    print(f"Grades: {sorted(grades, reverse=True)}")
```

### Ejemplo 2: lista de tareas

```python
todos = []

while True:
    print("\n1. Add task")
    print("2. View tasks")
    print("3. Complete task")
    print("4. Quit")
    
    choice = input("Choose: ")
    
    if choice == '1':
        task = input("Task: ")
        todos.append(task)
        print("Added!")
    
    elif choice == '2':
        if todos:
            for i, task in enumerate(todos, 1):
                print(f"{i}. {task}")
        else:
            print("No tasks")
    
    elif choice == '3':
        if todos:
            for i, task in enumerate(todos, 1):
                print(f"{i}. {task}")
            num = int(input("Complete #: ")) - 1
            if 0 <= num < len(todos):
                completed = todos.pop(num)
                print(f"Completed: {completed}")
        else:
            print("No tasks")
    
    elif choice == '4':
        break
```

### Ejemplo 3: procesamiento de datos

```python
# Datos de ventas (día, monto)
sales = [
    ("Monday", 1200),
    ("Tuesday", 1500),
    ("Wednesday", 980),
    ("Thursday", 1350),
    ("Friday", 2100)
]

# Encuentra el mejor día
best_day = max(sales, key=lambda x: x[1])
print(f"Best day: {best_day[0]} (${best_day[1]})")

# Calcula el total y el promedio
total = sum(amount for day, amount in sales)
average = total / len(sales)
print(f"Total: ${total}")
print(f"Average: ${average:.2f}")

# Días por encima del promedio
print("\nAbove average days:")
for day, amount in sales:
    if amount > average:
        print(f"  {day}: ${amount}")
```

```{admonition} Comprobación de IA
:class: tip
**Qué hacen aquí las herramientas de IA.** La IA escribe código de listas que suele funcionar, y a veces hace que dos nombres compartan una misma lista sin avisar.

**Lo que necesitas saber para revisarlas.** La diferencia entre una copia y un segundo nombre para la misma lista, y entre `sort()` y `sorted()`.

**Pruébalo.** Pídele a una IA que "haga una copia de seguridad de una lista antes de cambiarla". ¿Escribe `backup = books`? Cambia `books` e imprime `backup` para ver por qué importa. (No es para trabajos calificados; consulta la política de uso de IA del curso.)
```

## Resumen

✅ **Listas**: mutables, se escriben con corchetes `[]`  
✅ **Métodos de listas**: append, insert, remove, pop, sort, etc.  
✅ **Listas por comprensión**: una forma concisa de crear listas  
✅ **Tuplas**: inmutables, se escriben con paréntesis `()`  
✅ **Desempaquetado de tuplas**: asigna varias variables a la vez  
✅ **Elige con cuidado**: listas para datos que cambian, tuplas para datos fijos  

---

**Siguiente:** ¡practica con el cuaderno interactivo!
