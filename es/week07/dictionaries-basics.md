# Diccionarios en Python

## ¿Qué son los diccionarios?

Los diccionarios guardan datos como **pares clave-valor**. En lugar de acceder a los elementos por su posición (como en las listas), accedes a ellos con una clave que tiene significado.

```python
# Lista: acceso por posición
student_list = ["Alice", 20, "CS"]
print(student_list[0])  # "Alice"; pero ¿qué significa la posición 0?

# Diccionario: acceso por clave
student_dict = {
    "name": "Alice",
    "age": 20,
    "major": "CS"
}
print(student_dict["name"])  # "Alice"; ¡se explica solo!
```

## Crear diccionarios

### Sintaxis básica

```python
# Diccionario vacío
empty_dict = {}
also_empty = dict()

# Diccionario con elementos
person = {
    "name": "Bob",
    "age": 25,
    "city": "Chicago"
}

# Las claves y los valores pueden ser de distintos tipos
mixed = {
    "name": "Alice",      # clave de cadena, valor de cadena
    "age": 30,            # clave de cadena, valor entero
    "scores": [95, 87],   # clave de cadena, valor de lista
    "active": True        # clave de cadena, valor booleano
}
```

### Reglas de las claves

```{important}
**Las claves deben ser:**
- **Únicas**: una clave repetida sobrescribe el valor anterior
- **Inmutables**: cadenas, números y tuplas, SÍ; listas, NO

**Los valores pueden ser:**
- **De cualquier tipo**: cadenas, números, listas, ¡incluso otros diccionarios!
```

```python
# Claves válidas
valid = {
    "name": "Alice",      # clave de cadena ✓
    42: "answer",         # clave numérica ✓
    (1, 2): "coords"      # clave de tupla ✓
}

# Clave no válida
# invalid = {
#     [1, 2]: "value"   # clave de lista ✗ ¡ERROR!
# }
```

## Acceder a los valores de un diccionario

### Con corchetes

```python
person = {
    "name": "Alice",
    "age": 25,
    "city": "Boston"
}

# Accede por clave
print(person["name"])  # "Alice"
print(person["age"])   # 25

# ERROR si la clave no existe
# print(person["email"])  # ¡KeyError!
```

### El método .get() (¡más seguro!)

```python
person = {"name": "Alice", "age": 25}

# get() devuelve None si falta la clave
email = person.get("email")
print(email)  # None

# get() con valor predeterminado
email = person.get("email", "No email")
print(email)  # "No email"

# Compáralo con los corchetes
# person["email"]  # ¡Fallaría!
```

```{tip}
**¡Usa .get() cuando no estés seguro de que una clave exista!** Evita que el programa falle y te permite dar valores predeterminados.
```

## Modificar diccionarios

### Agregar y actualizar elementos

```python
person = {"name": "Alice"}

# Agrega un nuevo par clave-valor
person["age"] = 25
print(person)  # {"name": "Alice", "age": 25}

# Actualiza un valor existente
person["age"] = 26
print(person)  # {"name": "Alice", "age": 26}

# Agrega varios elementos
person["city"] = "Boston"
person["job"] = "Engineer"
```

### Eliminar elementos

```python
person = {
    "name": "Alice",
    "age": 25,
    "city": "Boston"
}

# del: quita un elemento por su clave
del person["city"]
print(person)  # {"name": "Alice", "age": 25}

# pop(): quita el elemento y devuelve su valor
age = person.pop("age")
print(age)     # 25
print(person)  # {"name": "Alice"}

# pop() con valor predeterminado (sin error si falta)
email = person.pop("email", "Not found")
print(email)   # "Not found"

# clear(): quita todos los elementos
person.clear()
print(person)  # {}
```

## Métodos de diccionarios

### Obtener claves, valores y elementos

```python
student = {
    "name": "Bob",
    "age": 20,
    "major": "CS",
    "gpa": 3.7
}

# Obtén todas las claves
keys = student.keys()
print(keys)  # dict_keys(['name', 'age', 'major', 'gpa'])

# Obtén todos los valores
values = student.values()
print(values)  # dict_values(['Bob', 20, 'CS', 3.7])

# Obtén todos los pares clave-valor
items = student.items()
print(items)  # dict_items([('name', 'Bob'), ('age', 20), ...])

# Convierte en listas
key_list = list(student.keys())
value_list = list(student.values())
```

### update(): combina diccionarios

```python
person = {"name": "Alice", "age": 25}
additional = {"city": "Boston", "job": "Engineer"}

# Agrega a person todos los elementos de additional
person.update(additional)
print(person)
# {"name": "Alice", "age": 25, "city": "Boston", "job": "Engineer"}

# update() sobrescribe las claves existentes
person.update({"age": 26, "state": "MA"})
print(person["age"])  # 26 (actualizado)
```

### setdefault(): agrega si falta

```python
person = {"name": "Alice"}

# Agrega la clave solo si no existe
person.setdefault("age", 25)
print(person)  # {"name": "Alice", "age": 25}

# Si la clave existe, no hace nada
person.setdefault("age", 30)
print(person["age"])  # ¡Sigue en 25, no cambió!
```

## Comprobar si algo pertenece

```python
person = {"name": "Alice", "age": 25, "city": "Boston"}

# Comprueba si la clave existe
if "age" in person:
    print(f"Age is {person['age']}")

if "email" not in person:
    print("No email on file")

# Esto comprueba CLAVES, no valores
print("Alice" in person)  # False (Alice es un valor, no una clave)
print("name" in person)   # True (name es una clave)
```

## Recorrer diccionarios con bucles

### Recorrer las claves

```python
person = {"name": "Alice", "age": 25, "city": "Boston"}

# Lo predeterminado: recorre las claves
for key in person:
    print(key)
# Salida:
# name
# age
# city

# Más explícito
for key in person.keys():
    print(f"{key}: {person[key]}")
```

### Recorrer los valores

```python
person = {"name": "Alice", "age": 25, "city": "Boston"}

for value in person.values():
    print(value)
# Salida:
# Alice
# 25
# Boston
```

### Recorrer los elementos (claves Y valores)

```python
person = {"name": "Alice", "age": 25, "city": "Boston"}

# La mejor forma de obtener la clave y el valor
for key, value in person.items():
    print(f"{key}: {value}")

# Salida:
# name: Alice
# age: 25
# city: Boston
```

## Diccionarios anidados

Los diccionarios pueden contener otros diccionarios:

```python
# Empresa con departamentos
company = {
    "engineering": {
        "manager": "Alice",
        "employees": 50,
        "budget": 2000000
    },
    "marketing": {
        "manager": "Bob",
        "employees": 20,
        "budget": 800000
    }
}

# Accede a los valores anidados
print(company["engineering"]["manager"])  # "Alice"
print(company["marketing"]["budget"])     # 800000

# Agrega un diccionario anidado
company["sales"] = {
    "manager": "Charlie",
    "employees": 30,
    "budget": 1500000
}
```

## Listas de diccionarios

Un patrón común para guardar varios registros:

```python
# Lista de registros de estudiantes
students = [
    {"name": "Alice", "age": 20, "major": "CS", "gpa": 3.8},
    {"name": "Bob", "age": 22, "major": "Math", "gpa": 3.6},
    {"name": "Charlie", "age": 21, "major": "CS", "gpa": 3.9}
]

# Procesa todos los estudiantes
for student in students:
    print(f"{student['name']} - GPA: {student['gpa']}")

# Encuentra estudiantes concretos
cs_students = [s for s in students if s["major"] == "CS"]
print(f"CS students: {len(cs_students)}")
```

## Diccionarios por comprensión

Crea diccionarios de forma concisa:

```python
# Crea un diccionario a partir de dos listas
keys = ["name", "age", "city"]
values = ["Alice", 25, "Boston"]
person = {k: v for k, v in zip(keys, values)}
print(person)  # {"name": "Alice", "age": 25, "city": "Boston"}

# Crea un diccionario con un cálculo
squares = {x: x**2 for x in range(5)}
print(squares)  # {0: 0, 1: 1, 2: 4, 3: 9, 4: 16}

# Con condición
even_squares = {x: x**2 for x in range(10) if x % 2 == 0}
print(even_squares)  # {0: 0, 2: 4, 4: 16, 6: 36, 8: 64}
```

## Ejemplos prácticos

### Ejemplo 1: gestor de contactos

```python
contacts = {}

def add_contact(name, phone, email):
    contacts[name] = {
        "phone": phone,
        "email": email
    }
    print(f"Added {name}")

def find_contact(name):
    if name in contacts:
        contact = contacts[name]
        print(f"Name: {name}")
        print(f"Phone: {contact['phone']}")
        print(f"Email: {contact['email']}")
    else:
        print(f"{name} not found")

# Úsalo
add_contact("Alice", "555-1234", "alice@email.com")
add_contact("Bob", "555-5678", "bob@email.com")
find_contact("Alice")
```

### Ejemplo 2: contador de palabras

```python
text = "the quick brown fox jumps over the lazy dog the fox"
words = text.split()

# Cuenta la frecuencia de las palabras
word_count = {}
for word in words:
    word_count[word] = word_count.get(word, 0) + 1

# Muestra los resultados
for word, count in word_count.items():
    print(f"{word}: {count}")

# Salida:
# the: 3
# quick: 1
# brown: 1
# fox: 2
# ...
```

### Ejemplo 3: libro de calificaciones

```python
gradebook = {
    "Alice": [95, 87, 92, 88],
    "Bob": [78, 85, 80, 82],
    "Charlie": [92, 94, 88, 90]
}

# Calcula los promedios
for student, grades in gradebook.items():
    average = sum(grades) / len(grades)
    print(f"{student}: {average:.1f}")

# Agrega una calificación nueva
gradebook["Alice"].append(90)

# Agrega un estudiante nuevo
gradebook["Diana"] = [88, 92, 85]
```

### Ejemplo 4: ajustes de configuración

```python
config = {
    "database": {
        "host": "localhost",
        "port": 5432,
        "name": "mydb"
    },
    "app": {
        "debug": True,
        "timeout": 30,
        "max_users": 100
    }
}

# Accede a los ajustes
db_host = config["database"]["host"]
debug_mode = config["app"]["debug"]

# Actualiza los ajustes
config["app"]["timeout"] = 60
```

## Patrones comunes

### Patrón de diccionario con valor predeterminado

```python
# Cuenta elementos usando get()
categories = {}
items = ["apple", "banana", "apple", "cherry", "banana", "apple"]

for item in items:
    categories[item] = categories.get(item, 0) + 1

print(categories)  # {"apple": 3, "banana": 2, "cherry": 1}
```

### Patrón de agrupación

```python
# Agrupa a los estudiantes por carrera
students = [
    {"name": "Alice", "major": "CS"},
    {"name": "Bob", "major": "Math"},
    {"name": "Charlie", "major": "CS"},
    {"name": "Diana", "major": "Math"}
]

by_major = {}
for student in students:
    major = student["major"]
    if major not in by_major:
        by_major[major] = []
    by_major[major].append(student["name"])

print(by_major)
# {"CS": ["Alice", "Charlie"], "Math": ["Bob", "Diana"]}
```

```{admonition} Comprobación de IA
:class: tip
**Qué hacen aquí las herramientas de IA.** La IA combina y actualiza diccionarios en una sola línea.

**Lo que necesitas saber para revisarlas.** Las claves son únicas, así que combinar dos diccionarios reemplaza valores sin avisar; `.get()` con un valor predeterminado evita el `KeyError`.

**Pruébalo.** Pídele a una IA que combine dos diccionarios de préstamos por sucursal. ¿Suma las cuentas, o uno de los diccionarios sobrescribe al otro? (No es para trabajos calificados; consulta la política de uso de IA del curso.)
```

## Resumen

✅ **Diccionarios**: pares clave-valor para datos asociativos  
✅ **Claves**: deben ser únicas e inmutables  
✅ **Valores**: pueden ser de cualquier tipo  
✅ **.get()**: acceso seguro con valores predeterminados  
✅ **Métodos**: keys(), values(), items(), update(), pop()  
✅ **Recorrido**: con bucles sobre claves, valores o elementos  
✅ **Anidamiento**: los diccionarios pueden contener diccionarios  
✅ **Uso en el mundo real**: contactos, configuraciones, registros de datos  

---

**Siguiente:** ¡practica con los ejercicios!
