# Programación orientada a objetos en Python

## ¿Por qué clases?

Imagina que llevas el registro de los libros de una biblioteca pequeña. Con lo que sabes hasta ahora, quizá recurras a listas paralelas:

```python
titles  = ["Dune", "Beloved", "Neuromancer"]
authors = ["Herbert", "Morrison", "Gibson"]
years   = [1965, 1987, 1984]
checked_out = [False, True, False]

# ¿Quién escribió el segundo libro?
print(authors[1])
```

Esto funciona hasta que deja de funcionar. Ordena una lista y las demás ya no coinciden. Inserta un libro en medio y tienes que acordarte de insertarlo en las cuatro. Agrega un quinto atributo y cada función que toca un libro necesita otro parámetro.

El problema es que los datos de un libro quedaron repartidos en cuatro lugares. Una **clase** te permite mantenerlos juntos:

```python
class Book:
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year
        self.checked_out = False

dune = Book("Dune", "Herbert", 1965)
print(dune.author)      # Herbert
```

Ahora un libro es una sola cosa. No puede desincronizarse consigo mismo.

```{note}
Una **clase** es el plano. Un **objeto** (o *instancia*) es algo construido a partir de ese plano. `Book` es la clase; `dune` es un objeto.
```

## Tu primera clase

```python
class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def bark(self):
        return f"{self.name} says Woof!"

buddy = Dog("Buddy", 3)
maisie = Dog("Maisie", 7)

print(buddy.bark())     # Buddy says Woof!
print(maisie.bark())    # Maisie says Woof!
print(maisie.age)       # 7
```

Tres cosas en las que fijarte:

- `class Dog:`: por convención, los nombres de clase usan `CapitalCase` (mayúscula inicial en cada palabra)
- `__init__` se ejecuta automáticamente cuando escribes `Dog(...)`
- El primer parámetro de todo método es `self`

## `__init__` y `self`

`__init__` es el **constructor**. Python lo llama por ti en el momento en que se crea un objeto, y su trabajo es preparar el estado inicial del objeto.

```python
class Student:
    def __init__(self, name, program):
        print(f"Creating a student record for {name}")
        self.name = name
        self.program = program
        self.credits = 0        # cada estudiante nuevo empieza en cero

s = Student("Ana", "MLIS")     # imprime "Creating a student record for Ana"
print(s.credits)               # 0
```

`self` es el objeto sobre el que se llamó el método. Cuando escribes `s.name`, Python pasa `s` como `self` tras bambalinas. Por eso escribes `def bark(self)` con un parámetro, pero llamas a `buddy.bark()` sin ninguno.

```{important}
Asignar `self.name = name` guarda el valor **en el objeto**. Un simple `name = name` dentro de un método crea una variable local que desaparece cuando el método termina: uno de los errores más comunes de quien empieza con la POO.
```

### Valores predeterminados

```python
class Student:
    def __init__(self, name, program="Undeclared", credits=0):
        self.name = name
        self.program = program
        self.credits = credits

a = Student("Ana", "MLIS", 12)
b = Student("Ben")                  # program y credits usan los valores predeterminados

print(b.program)    # Undeclared
```

## Atributos de instancia frente a atributos de clase

Un **atributo de instancia** pertenece a un objeto. Un **atributo de clase** lo comparten todos los objetos de esa clase.

```python
class Dog:
    species = "Canis familiaris"        # atributo de clase: compartido

    def __init__(self, name):
        self.name = name                # atributo de instancia: uno por objeto

buddy = Dog("Buddy")
maisie = Dog("Maisie")

print(buddy.species)     # Canis familiaris
print(maisie.species)    # Canis familiaris: el mismo valor, una sola copia
print(buddy.name)        # Buddy
print(maisie.name)       # Maisie: valores distintos
```

Los atributos de clase sirven para constantes y para contadores:

```python
class Robot:
    count = 0                    # cuántos robots existen

    def __init__(self, name):
        self.name = name
        Robot.count += 1         # fíjate: Robot.count, no self.count

r1 = Robot("Wall-E")
r2 = Robot("Eve")
print(Robot.count)               # 2
```

```{warning}
Nunca uses un valor mutable (una lista o un diccionario) como atributo de clase, salvo que quieras compartirlo. `history = []` a nivel de clase les da a *todos* los objetos la misma lista, y agregar algo desde un objeto lo cambia para todos. Pon el estado mutable en `__init__`: `self.history = []`.
```

## Métodos

Un **método** es una función que vive en una clase y conoce el objeto sobre el que se llamó.

```python
class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance
        self.history = []

    def deposit(self, amount):
        if amount <= 0:
            return False
        self.balance += amount
        self.history.append(f"Deposited ${amount}")
        return True

    def withdraw(self, amount):
        if amount <= 0 or amount > self.balance:
            return False
        self.balance -= amount
        self.history.append(f"Withdrew ${amount}")
        return True

    def statement(self):
        lines = [f"Account: {self.owner}", "-" * 30]
        lines.extend(self.history)
        lines.append(f"Balance: ${self.balance:.2f}")
        return "\n".join(lines)

account = BankAccount("Alice", 1000)
account.deposit(500)
account.withdraw(200)
print(account.statement())
```

Los métodos pueden llamar a otros métodos del mismo objeto a través de `self`:

```python
class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def describe(self):
        return f"{self.width}x{self.height} rectangle, area {self.area()}"

print(Rectangle(3, 4).describe())    # 3x4 rectangle, area 12
```

## `__str__`: objetos que se pueden imprimir

De forma predeterminada, imprimir un objeto te da algo inútil:

```python
book = Book("Dune", "Herbert", 1965)
print(book)      # <__main__.Book object at 0x104f2e910>
```

`__str__` le dice a Python cómo convertir tu objeto en texto legible:

```python
class Book:
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year

    def __str__(self):
        return f"'{self.title}' by {self.author} ({self.year})"

book = Book("Dune", "Herbert", 1965)
print(book)              # 'Dune' by Herbert (1965)
print(f"Reading {book}") # Reading 'Dune' by Herbert (1965)
```

```{tip}
Escribe un `__str__` para cada clase que crees. Toma treinta segundos y facilita muchísimo la depuración: cada `print()` empieza a decirte algo útil.
```

## Otros métodos especiales

Los métodos con doble guion bajo en el nombre conectan tu clase con la sintaxis integrada de Python.

```python
class Playlist:
    def __init__(self, name):
        self.name = name
        self.songs = []

    def add(self, song):
        self.songs.append(song)

    def __str__(self):
        return f"{self.name} ({len(self.songs)} songs)"

    def __len__(self):
        return len(self.songs)

    def __contains__(self, song):
        return song in self.songs

    def __eq__(self, other):
        return self.songs == other.songs

mix = Playlist("Study Mix")
mix.add("Clair de Lune")
mix.add("Blue in Green")

print(len(mix))                    # 2      : gracias a __len__
print("Blue in Green" in mix)      # True   : gracias a __contains__
print(mix)                         # Study Mix (2 songs)
```

| Método | Permite |
|--------|---------|
| `__str__` | `print(obj)`, `str(obj)`, f-strings |
| `__repr__` | Cómo se muestra el objeto en el intérprete y dentro de las listas |
| `__len__` | `len(obj)` |
| `__eq__` | `obj1 == obj2` |
| `__contains__` | `item in obj` |
| `__getitem__` | `obj[0]` |

## Herencia

La herencia permite que una clase parta de otra clase y cambie solo lo que es distinto.

```python
class LibraryItem:
    def __init__(self, title, item_id):
        self.title = title
        self.item_id = item_id
        self.checked_out = False

    def check_out(self):
        if self.checked_out:
            return f"{self.title} is already out"
        self.checked_out = True
        return f"Checked out: {self.title}"

    def loan_period(self):
        return 21        # días

    def __str__(self):
        return f"[{self.item_id}] {self.title}"


class DVD(LibraryItem):
    def loan_period(self):
        return 7         # los DVD se prestan por una semana, no por tres


class ReferenceBook(LibraryItem):
    def check_out(self):
        return f"{self.title} is reference — library use only"
```

```python
items = [
    LibraryItem("Dune", "B001"),
    DVD("Arrival", "D014"),
    ReferenceBook("Oxford English Dictionary", "R002"),
]

for item in items:
    print(item)
    print("  ", item.check_out())
    print("  ", f"{item.loan_period()} day loan")
```

`DVD` y `ReferenceBook` nunca definen `__init__` ni `__str__`: los heredan. Cada una **sobrescribe** solo el método que cambia.

```{note}
Esto es el **polimorfismo**: el bucle de arriba llama a `item.check_out()` sin saber ni importarle de qué clase es cada elemento. Cada objeto aporta su propio comportamiento.
```

### `super()`: ampliar en lugar de reemplazar

Cuando una clase hija necesita todo lo que hace la clase padre *más* algo extra, llama a `super()`:

```python
class Vehicle:
    def __init__(self, make, model):
        self.make = make
        self.model = model

    def describe(self):
        return f"{self.make} {self.model}"


class ElectricCar(Vehicle):
    def __init__(self, make, model, range_miles):
        super().__init__(make, model)      # ejecuta primero la preparación del padre
        self.range_miles = range_miles     # y luego agrega lo nuestro

    def describe(self):
        return f"{super().describe()} — {self.range_miles} mile range"


car = ElectricCar("Tesla", "Model 3", 272)
print(car.describe())     # Tesla Model 3 — 272 mile range
print(car.make)           # Tesla: atributo heredado
```

```{important}
Si una clase hija define `__init__` y olvida llamar a `super().__init__(...)`, los atributos del padre nunca se crean, y más adelante obtienes un `AttributeError`, lejos de la causa real.
```

## Encapsulamiento

Encapsular significa ocultar el interior de un objeto para que el código de fuera no pueda dejarlo en un estado no válido.

Python no tiene atributos realmente privados. En cambio, hay una convención: **un guion bajo al principio significa "interno, no lo toques".**

```python
class Thermostat:
    def __init__(self, temperature):
        self._temperature = temperature      # interno por convención
```

### Propiedades

Una `@property` te permite ejecutar código cuando se lee o se escribe un atributo, sin dejar de usar la sintaxis normal de atributos:

```python
class Thermostat:
    def __init__(self, celsius):
        self._celsius = celsius

    @property
    def celsius(self):
        return self._celsius

    @celsius.setter
    def celsius(self, value):
        if value < -273.15:
            raise ValueError("Below absolute zero")
        self._celsius = value

    @property
    def fahrenheit(self):
        """Computed on demand — never stored, so it can't go stale."""
        return self._celsius * 9 / 5 + 32


t = Thermostat(20)
print(t.celsius)       # 20        : llama al getter
print(t.fahrenheit)    # 68.0      : calculado
t.celsius = 25         # llama al setter, que valida
print(t.fahrenheit)    # 77.0      : coherente automáticamente

t.celsius = -300       # ValueError: Below absolute zero
```

La recompensa: `fahrenheit` nunca puede contradecir a `celsius`, porque no se guarda por separado.

## Composición: objetos dentro de objetos

La herencia dice que un DVD **es un** material de la biblioteca. La composición dice que una biblioteca **tiene** materiales. La mayoría de los diseños reales necesitan más composición que herencia.

```python
class Library:
    def __init__(self, name):
        self.name = name
        self.items = []          # una lista de objetos LibraryItem

    def add(self, item):
        self.items.append(item)

    def available(self):
        return [item for item in self.items if not item.checked_out]

    def __len__(self):
        return len(self.items)


crown = Library("Rebecca Crown Library")
crown.add(LibraryItem("Dune", "B001"))
crown.add(DVD("Arrival", "D014"))

crown.items[0].check_out()

print(f"{crown.name}: {len(crown)} items, {len(crown.available())} available")
```

```{tip}
Cuando dudes entre las dos, dilo en voz alta. "Un DVD **es un** material de la biblioteca": herencia. "Una biblioteca **tiene** materiales": composición. Si ninguna de las dos oraciones suena bien, probablemente quieras una función sencilla.
```

## Diseñar una clase

Antes de escribir `class`, responde cuatro preguntas:

1. **¿Qué es esta cosa?** Un sustantivo. `Book`, `Robot`, `Playlist`; no `BookManagerHelper`.
2. **¿Qué sabe?** Eso se convierte en los atributos que se ponen en `__init__`.
3. **¿Qué puede hacer?** Eso se convierte en los métodos.
4. **¿Qué debe cumplirse siempre?** Un saldo nunca es negativo; una temperatura nunca está por debajo del cero absoluto. Hazlo cumplir en el setter o en el método.

```{note}
Si una clase solo tiene datos y ningún comportamiento, quizá te sirva mejor un diccionario. Si solo tiene comportamiento y ningún dato, quizá te sirva mejor una función. Las clases valen la pena cuando los datos y el comportamiento van juntos.
```

## Ejemplo práctico: una búsqueda en el catálogo

Todo lo anterior, en un programa pequeño:

```python
class CatalogRecord:
    def __init__(self, title, author, year, subjects=None):
        self.title = title
        self.author = author
        self.year = year
        self.subjects = subjects or []

    def matches(self, term):
        """True if the term appears in any searchable field."""
        term = term.lower()
        haystack = [self.title, self.author] + self.subjects
        return any(term in field.lower() for field in haystack)

    def __str__(self):
        return f"{self.author} ({self.year}). {self.title}."


class Catalog:
    def __init__(self):
        self.records = []

    def add(self, record):
        self.records.append(record)

    def search(self, term):
        return [r for r in self.records if r.matches(term)]

    def __len__(self):
        return len(self.records)


catalog = Catalog()
catalog.add(CatalogRecord("Dune", "Herbert, Frank", 1965, ["science fiction", "ecology"]))
catalog.add(CatalogRecord("Beloved", "Morrison, Toni", 1987, ["historical fiction"]))
catalog.add(CatalogRecord("Silent Spring", "Carson, Rachel", 1962, ["ecology", "environment"]))

print(f"Catalog holds {len(catalog)} records\n")

for record in catalog.search("ecology"):
    print(record)
```

Salida:

```
Catalog holds 3 records

Herbert, Frank (1965). Dune.
Carson, Rachel (1962). Silent Spring.
```

## Mirando hacia adelante: tu robot es un objeto

El Bloque 4 te pide construir un robot virtual. Todo lo de esta página es lo que lo hace posible:

```python
class Robot:
    def __init__(self, x, y):
        self.x = x                  # lo que sabe: su posición
        self.y = y
        self.direction = "north"
        self.log = []               # y su propio historial

    def move_forward(self):         # lo que puede hacer
        if self.direction == "north":
            self.y += 1
        elif self.direction == "south":
            self.y -= 1
        elif self.direction == "east":
            self.x += 1
        else:
            self.x -= 1
        self.log.append(f"moved {self.direction} to ({self.x}, {self.y})")

    def turn_right(self):
        order = ["north", "east", "south", "west"]
        i = order.index(self.direction)
        self.direction = order[(i + 1) % 4]

    def __str__(self):
        return f"Robot at ({self.x}, {self.y}) facing {self.direction}"


robot = Robot(0, 0)
robot.move_forward()
robot.turn_right()
robot.move_forward()
print(robot)                    # Robot at (1, 1) facing east
print(len(robot.log), "moves logged")
```

Un robot es un objeto de manual: tiene un estado que cambia con el tiempo, un comportamiento que depende de ese estado y una tarea que sería un tormento escribir con variables sueltas.

## Errores comunes

| Error | Síntoma | Solución |
|---------|---------|-----|
| Olvidar `self` al definir un método | `TypeError: takes 0 positional arguments but 1 was given` | `def method(self):` |
| Escribir `name = name` en lugar de `self.name = name` | El atributo no existe después | Asígnalo a `self` |
| Atributo de clase mutable (`items = []`) | Todos los objetos comparten una lista | Ponlo en `__init__` |
| `__init__` de la clase hija sin `super().__init__()` | `AttributeError` en los atributos heredados | Llama primero a `super()` |
| Sin `__str__` | `<object at 0x7f...>` al imprimir | Agrega `__str__` |
| Heredar cuando querías composición | Jerarquías incómodas y profundas | Di en voz alta "es un" o "tiene un" |

```{admonition} Comprobación de IA
:class: tip
**Qué hacen aquí las herramientas de IA.** La IA genera clases rápidamente, a veces jerarquías elaboradas donde bastaría un diccionario y una función.

**Lo que necesitas saber para revisarlas.** Cuándo ayuda una clase, qué hacen `self` y `__init__`, y la trampa del argumento predeterminado mutable (`def __init__(self, books=[])`).

**Pruébalo.** Pídele a una IA una clase `Patron` que guarde una lista de libros prestados. Crea dos usuarios y préstale un libro a uno. ¿El otro usuario también lo "tiene"? (No es para trabajos calificados; consulta la política de uso de IA del curso.)
```

## Resumen

✅ **Clase**: un plano; **objeto**: algo construido a partir de él  
✅ **`__init__`**: se ejecuta al crear el objeto y prepara su estado inicial  
✅ **`self`**: el objeto sobre el que se llamó el método  
✅ **Atributos de instancia frente a atributos de clase**: uno por objeto o compartidos  
✅ **`__str__`**: hace que tus objetos se puedan imprimir  
✅ **Herencia + `super()`**: reutiliza al padre y sobrescribe lo que cambia  
✅ **Propiedades**: validan al asignar y calculan al leer  
✅ **Composición**: "tiene un" suele ser más acertado que "es un"
