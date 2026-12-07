# Métodos de cadenas y entrada del usuario

## Métodos de cadenas

Python ofrece muchos métodos integrados para manipular cadenas. Recuerda: **las cadenas son inmutables**; estos métodos devuelven cadenas NUEVAS y no cambian la original.

### Métodos para cambiar mayúsculas y minúsculas

```python
message = "hello WORLD"

print(message.upper())      # "HELLO WORLD"
print(message.lower())      # "hello world"
print(message.title())      # "Hello World"
print(message.capitalize()) # "Hello world"
```

**Cuándo usar cada uno:**
- `.upper()`: comparar cadenas (sin distinguir mayúsculas), siglas
- `.lower()`: normalizar la entrada para compararla
- `.title()`: nombres, títulos
- `.capitalize()`: oraciones

### Quitar espacios en blanco

```python
text = "   hello world   "

print(text.strip())   # "hello world" (ambos extremos)
print(text.lstrip())  # "hello world   " (solo a la izquierda)
print(text.rstrip())  # "   hello world" (solo a la derecha)
```

```{tip}
**¡Aplica siempre `.strip()` a la entrada del usuario!** Es común que los usuarios agreguen espacios sin querer.
```

### Buscar y reemplazar

```python
sentence = "Python is fun. Python is powerful."

# Reemplazar
new_sentence = sentence.replace("Python", "Programming")
print(new_sentence)  # "Programming is fun. Programming is powerful."

# Buscar (devuelve el índice, o -1 si no lo encuentra)
position = sentence.find("fun")
print(position)  # 10

# Contar las apariciones
count = sentence.count("Python")
print(count)  # 2
```

### Dividir y unir

```python
# Split: divide la cadena en una lista
sentence = "apple,banana,cherry,date"
fruits = sentence.split(",")
print(fruits)  # ['apple', 'banana', 'cherry', 'date']

# Divide por los espacios en blanco (lo predeterminado)
words = "Hello world from Python".split()
print(words)  # ['Hello', 'world', 'from', 'Python']

# Join: combina una lista en una cadena
fruits = ['apple', 'banana', 'cherry']
result = ", ".join(fruits)
print(result)  # "apple, banana, cherry"
```

### Revisar el contenido de una cadena

```python
filename = "document.pdf"
email = "user@example.com"

# Empieza con / termina con
print(filename.endswith(".pdf"))  # True
print(email.startswith("admin"))  # False

# Comprueba si todos los caracteres son...
print("123".isdigit())    # True
print("abc".isalpha())    # True
print("abc123".isalnum()) # True
```

## Entrada del usuario

La función `input()` te permite obtener datos de los usuarios.

### Entrada básica

```python
name = input("What is your name? ")
print("Hello,", name)
```

**Salida:**
```
What is your name? Alice
Hello, Alice
```

### Regla fundamental: input devuelve cadenas

```python
age = input("How old are you? ")
print(type(age))  # <class 'str'>: ¡es una CADENA!

# Esto causará un error:
# next_year = age + 1  # ¡TypeError!

# Primero hay que convertir:
age_num = int(age)
next_year = age_num + 1
print("Next year you'll be", next_year)
```

### Convertir la entrada

```python
# Obtén un número
age = int(input("Enter your age: "))

# Obtén un decimal
price = float(input("Enter price: "))

# Varios datos en una sola línea
full_name = input("Enter first and last name: ")
first, last = full_name.split()  # Divide en dos partes
```

### Validar la entrada

Comprueba siempre que la entrada sea lo que esperas:

```python
# Validación sencilla
age_str = input("Enter your age: ")

if age_str.isdigit():
    age = int(age_str)
    print("Your age is:", age)
else:
    print("That's not a valid age!")

# Mejor validación con try/except (adelanto)
try:
    age = int(input("Enter your age: "))
    if age < 0 or age > 120:
        print("That age seems unlikely!")
    else:
        print("Your age is:", age)
except ValueError:
    print("Please enter a number!")
```

## Formato de cadenas

### F-strings (recomendadas; Python 3.6+)

La forma moderna y limpia de dar formato a las cadenas:

```python
name = "Alice"
age = 25
height = 5.7

# F-string básica
message = f"My name is {name} and I'm {age} years old."
print(message)

# Expresiones dentro de {}
print(f"Next year I'll be {age + 1}")
print(f"My height in inches: {height * 12}")

# Formato de números
pi = 3.14159265359
print(f"Pi to 2 decimals: {pi:.2f}")  # 3.14
print(f"Pi to 4 decimals: {pi:.4f}")  # 3.1416

price = 19.5
print(f"Price: ${price:.2f}")  # Price: $19.50
```

### El método .format()

Más antiguo, pero se sigue usando:

```python
name = "Bob"
score = 95.7

message = "Student {} scored {:.1f}%".format(name, score)
print(message)  # Student Bob scored 95.7%

# Marcadores con nombre
message = "Hello {name}, you scored {score}".format(name="Alice", score=100)
```

### Especificaciones de formato

```python
number = 1234.5678

print(f"{number:.2f}")   # 1234.57 (2 decimales)
print(f"{number:.0f}")   # 1235 (redondeado, sin decimales)
print(f"{number:,.2f}")  # 1,234.57 (con separador de miles)
print(f"{number:10.2f}") # "   1234.57" (ancho 10, alineado a la derecha)
```

## Caracteres de escape

Caracteres especiales dentro de las cadenas:

```python
# Salto de línea
print("Line 1\nLine 2")
# Salida:
# Line 1
# Line 2

# Tabulación
print("Name:\tAlice\nAge:\t25")
# Salida:
# Name:   Alice
# Age:    25

# Barra invertida
print("Path: C:\\Users\\Documents")
# Salida: Path: C:\Users\Documents

# Comillas dentro de las cadenas
print("She said, \"Hello!\"")
# Salida: She said, "Hello!"

# Alternativa: usa otro tipo de comillas
print('She said, "Hello!"')
```

## Rebanado de cadenas

Accede a partes de las cadenas mediante índices:

```python
text = "Python"
#       012345  (índices positivos)
#      -6-5-4-3-2-1 (índices negativos)

# Un solo carácter
print(text[0])   # "P"
print(text[-1])  # "n" (el último carácter)

# Rebanado [inicio:fin]
print(text[0:3]) # "Pyt" (índices 0, 1, 2)
print(text[2:])  # "thon" (del índice 2 al final)
print(text[:4])  # "Pyth" (del principio al índice 4)

# Rebanado negativo
print(text[-3:]) # "hon" (los 3 últimos caracteres)

# Valor de paso [inicio:fin:paso]
print(text[::2])  # "Pto" (uno de cada 2 caracteres)
print(text[::-1]) # "nohtyP" (¡al revés!)
```

## Ejemplos prácticos

### Ejemplo 1: limpiar y dar formato a un nombre

```python
# Obtén el nombre del usuario
name = input("Enter your full name: ")

# Límpialo
name = name.strip()  # Quita los espacios de más
name = name.title()  # Pon bien las mayúsculas

print(f"Welcome, {name}!")
```

### Ejemplo 2: validador de correo electrónico (sencillo)

```python
email = input("Enter your email: ").strip().lower()

if "@" in email and "." in email:
    if email.endswith(".com") or email.endswith(".edu"):
        print("Email looks valid!")
    else:
        print("Email must end with .com or .edu")
else:
    print("Email must contain @ and a domain")
```

### Ejemplo 3: construye un recibo

```python
# Obtén los datos de la compra
item = input("Item name: ").strip().title()
price = float(input("Price: $"))
quantity = int(input("Quantity: "))

# Calcula
subtotal = price * quantity
tax = subtotal * 0.08
total = subtotal + tax

# Imprime el recibo con formato
print("\n" + "=" * 30)
print("RECEIPT")
print("=" * 30)
print(f"Item:     {item}")
print(f"Price:    ${price:.2f}")
print(f"Quantity: {quantity}")
print("-" * 30)
print(f"Subtotal: ${subtotal:.2f}")
print(f"Tax:      ${tax:.2f}")
print(f"TOTAL:    ${total:.2f}")
print("=" * 30)
```

## Ejercicios de práctica

```{admonition} Pruébalo tú
:class: tip

1. **Formateador de nombres:**
   - Pide el nombre y el apellido
   - Muéstralos en los formatos "APELLIDO, Nombre" y "Nombre Apellido"

2. **Contador de palabras:**
   - Pide una oración al usuario
   - Cuenta el total de palabras
   - Cuenta cuántas veces aparece una palabra concreta

3. **Validador de contraseñas:**
   - Comprueba que la longitud sea >= 8
   - Que contenga mayúsculas y minúsculas
   - Que contenga al menos un dígito

4. **Historias locas (Mad Libs):**
   - Pide un sustantivo, un verbo, un adjetivo y un lugar
   - Insértalos en una plantilla de historia
```

```{admonition} Comprobación de IA
:class: tip
**Qué hacen aquí las herramientas de IA.** Cuando le pides que "limpie" un texto, la IA encadena métodos de cadenas como `.strip()`, `.lower()` y `.title()`.

**Lo que necesitas saber para revisarlas.** Qué le hace realmente cada método a los datos reales. `.title()`, por ejemplo, convierte "McDonald" en "Mcdonald" y "van der Berg" en "Van Der Berg".

**Pruébalo.** Pídele a una IA que limpie una lista de nombres que incluya "McDonald", "O'Neil", "José" y "van der Berg". ¿A quién le cambió el nombre su código? (No es para trabajos calificados; consulta la política de uso de IA del curso.)
```

## Resumen

✅ **Métodos de cadenas**: herramientas potentes para manipular texto  
✅ **Entrada del usuario**: siempre devuelve cadenas; valídala y conviértela  
✅ **F-strings**: formato moderno y limpio  
✅ **Caracteres de escape**: para necesidades de formato especiales  
✅ **Rebanado**: extrae partes de las cadenas con eficiencia  

---

**Siguiente:** ¡sigue practicando con más ejercicios!
