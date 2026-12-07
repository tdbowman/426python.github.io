# Módulos de Python

## ¿Qué son los módulos?

Un módulo es simplemente un archivo de Python (`.py`) que contiene funciones, variables y clases. Los módulos te permiten organizar el código y reutilizarlo en distintos proyectos.

```python
# ¡Todo este archivo podría ser un módulo!
# my_module.py

def greet(name):
    return f"Hello, {name}!"

PI = 3.14159

def circle_area(radius):
    return PI * radius ** 2
```

## Importar módulos

### Importación básica

```python
# Importa el módulo completo
import math

# Usa module.function()
result = math.sqrt(16)
print(result)  # 4.0

print(math.pi)  # 3.141592653589793
```

### from … import

```python
# Importa elementos concretos
from math import sqrt, pi

# Úsalos directamente, sin el nombre del módulo
result = sqrt(16)
print(result)  # 4.0
print(pi)      # 3.141592653589793
```

### Importar con un alias

```python
# Dale al módulo un nombre más corto
import datetime as dt

now = dt.datetime.now()
print(now)

# O para importaciones concretas
from datetime import datetime as DateTime
now = DateTime.now()
```

### Importar todo (¡no se recomienda!)

```python
# Importa todos los elementos
from math import *

# Puedes usarlo todo sin prefijo
print(sqrt(16))  # 4.0
print(pi)        # 3.141592653589793

# PERO: ¡puede causar choques de nombres!
```

```{warning}
**Evita `from module import *`**  
No queda claro qué nombres importas, ¡y puede sobrescribir tus variables!
```

## Módulos populares de la biblioteca estándar

### math: funciones matemáticas

```python
import math

# Constantes
print(math.pi)     # 3.141592653589793
print(math.e)      # 2.718281828459045

# Funciones
print(math.sqrt(16))      # 4.0
print(math.ceil(4.3))     # 5
print(math.floor(4.7))    # 4
print(math.pow(2, 3))     # 8.0
print(math.sin(math.pi/2))  # 1.0
print(math.log(10))       # 2.302585092994046
```

### random: números aleatorios

```python
import random

# Número de punto flotante aleatorio entre 0 y 1
print(random.random())

# Entero aleatorio dentro de un rango
print(random.randint(1, 10))  # de 1 a 10, ambos incluidos

# Elección aleatoria de una lista
colors = ["red", "green", "blue"]
print(random.choice(colors))

# Baraja una lista
cards = [1, 2, 3, 4, 5]
random.shuffle(cards)
print(cards)

# Muestra aleatoria (varias elecciones)
print(random.sample([1, 2, 3, 4, 5], 3))
```

### datetime: fechas y horas

```python
from datetime import datetime, date, timedelta

# Fecha y hora actuales
now = datetime.now()
print(now)  # 2024-12-21 14:30:45.123456

# Solo la fecha actual
today = date.today()
print(today)  # 2024-12-21

# Crea una fecha concreta
birthday = date(1990, 5, 15)
print(birthday)

# Aritmética de fechas
tomorrow = today + timedelta(days=1)
next_week = today + timedelta(weeks=1)

# Formato
print(now.strftime("%Y-%m-%d"))  # 2024-12-21
print(now.strftime("%B %d, %Y"))  # December 21, 2024
```

### os: interfaz con el sistema operativo

```python
import os

# Carpeta actual
print(os.getcwd())

# Lista los archivos de la carpeta
print(os.listdir('.'))

# Comprueba si un archivo existe
print(os.path.exists('myfile.txt'))

# Une rutas (funciona en cualquier sistema operativo)
path = os.path.join('folder', 'subfolder', 'file.txt')

# Obtén información del archivo
# size = os.path.getsize('myfile.txt')
```

### sys: parámetros propios del sistema

```python
import sys

# Versión de Python
print(sys.version)

# Argumentos de la línea de comandos
print(sys.argv)

# Termina el programa
# sys.exit()

# Ruta de búsqueda de módulos
print(sys.path)
```

## Crear tus propios módulos

### Paso 1: crea un archivo de módulo

```python
# my_utils.py

def greet(name):
    """Greet someone by name."""
    return f"Hello, {name}!"

def add(a, b):
    """Add two numbers."""
    return a + b

# Variable a nivel de módulo
VERSION = "1.0"
```

### Paso 2: impórtalo y úsalo

```python
# main.py (en la misma carpeta)

import my_utils

message = my_utils.greet("Alice")
print(message)  # "Hello, Alice!"

result = my_utils.add(5, 3)
print(result)  # 8

print(my_utils.VERSION)  # "1.0"
```

### if __name__ == "__main__"

Esto permite que cierto código se ejecute solo cuando el archivo se ejecuta directamente:

```python
# my_module.py

def greet(name):
    return f"Hello, {name}!"

# Esto se ejecuta solo si el archivo se ejecuta directamente
if __name__ == "__main__":
    print("Running module directly")
    print(greet("Test"))
    
# Al importarlo, solo están disponibles las funciones
```

```python
# Cuando ejecutas: python my_module.py
# Salida: Running module directly
#         Hello, Test!

# Cuando importas: import my_module
# ¡Sin salida! Solo las funciones disponibles.
```

## Funciones útiles para los módulos

### dir(): lista el contenido de un módulo

```python
import math

# Mira qué hay en el módulo
print(dir(math))
# ['__doc__', '__name__', 'acos', 'asin', 'atan', 'ceil',
#  'cos', 'e', 'exp', 'floor', 'log', 'pi', 'pow', 'sin',
#  'sqrt', 'tan', ...]
```

### help(): obtén la documentación

```python
import math

# Ayuda sobre el módulo
help(math)

# Ayuda sobre una función concreta
help(math.sqrt)
```

## Ruta de búsqueda de módulos

Python busca los módulos en lugares concretos:

```python
import sys
print(sys.path)

# Orden habitual:
# 1. La carpeta actual
# 2. La variable de entorno PYTHONPATH
# 3. Las carpetas de la biblioteca estándar
# 4. site-packages (módulos de terceros)
```

## Paquetes

Los paquetes son carpetas que contienen módulos y un archivo especial `__init__.py`:

```
my_package/
    __init__.py
    module1.py
    module2.py
    subpackage/
        __init__.py
        module3.py
```

```python
# Importa desde un paquete
from my_package import module1
from my_package.subpackage import module3
```

## Ejemplo práctico: un módulo de utilidades

```python
# utils.py

import random
import datetime

def random_date(start_year, end_year):
    """Generate random date between years."""
    year = random.randint(start_year, end_year)
    month = random.randint(1, 12)
    day = random.randint(1, 28)  # Mantenlo sencillo
    return datetime.date(year, month, day)

def format_currency(amount):
    """Format number as currency."""
    return f"${amount:,.2f}"

def validate_email(email):
    """Basic email validation."""
    return "@" in email and "." in email

if __name__ == "__main__":
    # Prueba las funciones
    print(random_date(2020, 2024))
    print(format_currency(1234.5))
    print(validate_email("user@example.com"))
```

```python
# main.py

import utils

date = utils.random_date(2020, 2024)
print(f"Random date: {date}")

price = utils.format_currency(99.99)
print(f"Price: {price}")

if utils.validate_email("test@example.com"):
    print("Valid email!")
```

```{admonition} Comprobación de IA
:class: tip
**Qué hacen aquí las herramientas de IA.** La IA sugiere paquetes para instalar y a veces nombra paquetes que no existen. Hay atacantes que publican paquetes falsos con esos nombres inventados.

**Lo que necesitas saber para revisarlas.** La diferencia entre la biblioteca estándar y los paquetes de terceros, y cómo revisar un paquete en [pypi.org](https://pypi.org) antes de instalarlo con `pip install`.

**Pruébalo.** Pregúntale a una IA qué paquete usar para leer archivos de Excel. Busca primero cada sugerencia en pypi.org: ¿existe, quién lo mantiene y cuándo se actualizó por última vez? (No es para trabajos calificados; consulta la política de uso de IA del curso.)
```

## Resumen

✅ **Módulos**: organizan el código en archivos reutilizables  
✅ **import**: carga módulos en tu programa  
✅ **Biblioteca estándar**: una enorme colección de módulos integrados  
✅ **Crear módulos**: cualquier archivo .py es un módulo  
✅ **`__name__ == "__main__"`**: código para ejecución directa  
✅ **Paquetes**: organizan módulos relacionados  

---

**Siguiente:** ¡trabaja con archivos en la semana 9!
